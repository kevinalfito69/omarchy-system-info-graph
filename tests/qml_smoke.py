#!/usr/bin/env python3
"""Load the real widget in an isolated offscreen Quickshell; no desktop changes."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

repo = Path(__file__).resolve().parents[1]
shell = Path(os.environ.get('OMARCHY_PATH', '/usr/share/omarchy')) / 'shell'
if not (shell / 'Commons').is_dir():
    raise SystemExit('Omarchy Quattro shell imports are required')

qml = '''import QtQuick
import QtQuick.Window
import Quickshell
import qs.Commons
import "Graphs"
ShellRoot {
    Window {
        id: rootWindow
        visible: true; width: 300; height: 170
        QtObject {
            id: host
            property bool vertical: false
            property int barSize: 30
            property color barForeground: Color.foreground
            property color urgent: Color.urgent
            property string fontFamily: Style.fontFamily
            property bool foregroundAnimationEnabled: false
            function registerClickTarget(item) {}
            function unregisterClickTarget(item) {}
            function hideTooltip(item) {}
            function showTooltip(item, text) {}
        }
        Widget { id: widget; anchors.centerIn: parent; bar: host }
        function checkCaptions(expected) {
            var boxes = []
            function walk(item) {
                if (!item) return
                if (item.objectName === "graphCaption") boxes.push(item)
                var kids = item.children
                if (kids) for (var i = 0; i < kids.length; i++) walk(kids[i])
            }
            walk(widget)
            if (boxes.length !== 3) throw new Error("Expected 3 captions, got " + boxes.length)
            for (var j = 0; j < boxes.length; j++)
                if (boxes[j].visible !== expected) throw new Error("Caption visibility mismatch")
        }
        Timer {
            interval: 3500; running: true
            onTriggered: {
                if (!widget.ready || widget.samples.length < 2 || widget.failed)
                    throw new Error("Sampler did not produce valid data")
                if (widget.implicitWidth !== 236) throw new Error("Horizontal geometry")
                if (!widget.showLabels) throw new Error("Labels should default on")
                rootWindow.checkCaptions(true)
                widget.settings = { showLabels: false }
                if (widget.showLabels) throw new Error("showLabels false ignored")
                rootWindow.checkCaptions(false)
                widget.settings = { showLabels: true }
                if (!widget.showLabels) throw new Error("showLabels true ignored")
                rootWindow.checkCaptions(true)
                host.vertical = true
                Color.accent = "#89b4fa"
                Color.urgent = "#f38ba8"
                finish.start()
            }
        }
        Timer {
            id: finish; interval: 300
            onTriggered: {
                if (widget.implicitWidth !== 30 || widget.implicitHeight !== 134)
                    throw new Error("Vertical geometry")
                console.log("SYSTEM_GRAPHS_SMOKE_PASS", widget.samples.length)
                Qt.quit()
            }
        }
    }
}
'''
with tempfile.TemporaryDirectory(prefix='system-graphs-test-') as temporary:
    root = Path(temporary)
    (root / 'Commons').symlink_to(shell / 'Commons', target_is_directory=True)
    (root / 'Ui').symlink_to(shell / 'Ui', target_is_directory=True)
    (root / 'Graphs').symlink_to(repo, target_is_directory=True)
    (root / 'imports/qs').mkdir(parents=True)
    (root / 'imports/qs/Commons').symlink_to(shell / 'Commons', target_is_directory=True)
    (root / 'imports/qs/Ui').symlink_to(shell / 'Ui', target_is_directory=True)
    lint = next((path for path in (shutil.which('qmllint6'), '/usr/lib/qt6/bin/qmllint',
                                   shutil.which('qmllint')) if path and Path(path).is_file()), None)
    if not lint:
        raise SystemExit('qmllint not found')
    subprocess.run([lint, '-I', str(root / 'imports'), str(repo / 'Widget.qml')], check=True)
    (root / 'shell.qml').write_text(qml)
    (root / 'runtime').mkdir(mode=0o700)
    env = dict(os.environ, QT_QPA_PLATFORM='offscreen', QT_QPA_PLATFORMTHEME='generic',
               QT_QUICK_BACKEND='software', XDG_RUNTIME_DIR=str(root / 'runtime'))
    env.pop('WAYLAND_DISPLAY', None)
    result = subprocess.run(['quickshell', '-p', str(root), '--no-color'], env=env,
                            capture_output=True, text=True, timeout=12)
    output = result.stdout + result.stderr
    print(output)
    if result.returncode or 'SYSTEM_GRAPHS_SMOKE_PASS' not in output or 'ReferenceError' in output or 'TypeError' in output:
        raise SystemExit('QML smoke test failed')
print('PASS: QML lint, live sampler, horizontal/vertical layout and theme repaint')
