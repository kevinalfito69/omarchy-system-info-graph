pragma ComponentBehavior: Bound
import QtQuick
import Quickshell.Io
import qs.Ui
import qs.Commons

BarWidget {
    id: root
    moduleName: "io.github.kevinalfito69.system-graphs"
    readonly property int graphWidth: Math.max(48, Math.min(160, Number(setting("graphWidth", 76)) || 76))
    readonly property int historySize: Math.max(15, Math.min(180, Number(setting("historySeconds", 60)) || 60))
    readonly property bool signalMode: setting("networkMode", "traffic") === "signal"
    readonly property real netFloorKiB: Math.max(0, Number(setting("netFloorKiB", 1)) || 0)
    readonly property bool showLabels: setting("showLabels", true) !== false
    readonly property int tileWidth: vertical ? Math.max(24, barSize - 4) : graphWidth
    readonly property int tileHeight: vertical ? 42 : Math.max(24, barSize - 4)
    property var samples: []
    property var latest: ({cpu: 0, ram: 0, rx: 0, tx: 0, signal: null, interface: "", memoryUsed: 0, memoryTotal: 0})
    property bool ready: false
    property bool failed: false
    property real lastSample: 0
    property bool stale: false
    readonly property bool unavailable: failed || stale || !ready
    implicitWidth: vertical ? barSize : tileWidth * 3 + 8
    implicitHeight: vertical ? tileHeight * 3 + 8 : barSize

    function rate(n) {
        if (n >= 1048576) return (n / 1048576).toFixed(1) + " MiB/s"
        if (n >= 1024) return (n / 1024).toFixed(1) + " KiB/s"
        return Math.round(n) + " B/s"
    }
    function gib(n) { return (n / 1073741824).toFixed(1) + " GiB" }
    function tip(index) {
        if (unavailable) return failed || stale ? "System Graphs: sampler unavailable" : "System Graphs: collecting first sample…"
        if (index === 0) return "CPU  " + latest.cpu.toFixed(1) + "%\nHistory: " + historySize + " seconds"
        if (index === 1) return "RAM  " + latest.ram.toFixed(1) + "%\n" + gib(latest.memoryUsed) + " / " + gib(latest.memoryTotal) + "\nUsed = total − available"
        return (latest.interface || "Offline") + "\n↓ " + rate(latest.rx) + "   ↑ " + rate(latest.tx)
            + "\nWi-Fi signal: " + (latest.signal === null ? "not available (wired/VPN/offline)" : latest.signal + "%")
            + (signalMode ? "" : "\nTraffic graph auto-scales after subtracting a combined " + netFloorKiB + " KiB/s noise floor from download + upload")
    }

    Process {
        id: collector
        command: ["python3", "-u", Qt.resolvedUrl("collect.py").toString().replace(/^file:\/\//, "")]
        running: true
        stdout: SplitParser {
            onRead: function(line) {
                try {
                    const sample = JSON.parse(line)
                    root.latest = sample
                    root.samples = root.samples.concat([sample]).slice(-root.historySize)
                    root.lastSample = Date.now()
                    root.ready = true
                    root.failed = false
                    root.stale = false
                } catch (error) { root.failed = true }
            }
        }
        onRunningChanged: { if (!running) { root.failed = true; retry.restart() } }
    }
    Timer { id: retry; interval: 5000; onTriggered: collector.running = true }
    Timer {
        interval: 2000; repeat: true; running: true
        onTriggered: root.stale = root.ready && Date.now() - root.lastSample > 5000
    }

    Grid {
        anchors.centerIn: parent
        columns: root.vertical ? 1 : 3
        spacing: 4
        Repeater {
            model: 3
            delegate: Rectangle {
                id: tile
                required property int index
                width: root.tileWidth
                height: root.tileHeight
                color: Color.background
                border.color: Qt.alpha(Color.foreground, 0.24)
                border.width: 1
                clip: true
                readonly property color primaryColor: Color.accent
                readonly property color secondaryColor: Color.urgent
                onPrimaryColorChanged: graph.requestPaint()
                onSecondaryColorChanged: graph.requestPaint()
                Connections {
                    target: root
                    function onSamplesChanged() { graph.requestPaint() }
                    function onSignalModeChanged() { graph.requestPaint() }
                    function onHistorySizeChanged() { graph.requestPaint() }
                }
                Canvas {
                    id: graph
                    anchors.fill: parent
                    anchors.margins: 1
                    onWidthChanged: requestPaint()
                    onHeightChanged: requestPaint()
                    onPaint: {
                        const ctx = getContext("2d")
                        ctx.clearRect(0, 0, width, height)
                        const data = root.samples
                        if (!data.length) return
                        const floorRate = root.netFloorKiB * 1024
                        let span = 1024
                        if (tile.index === 2 && !root.signalMode) {
                            for (let s of data) span = Math.max(span, s.rx + s.tx - floorRate)
                        }
                        const step = width / root.historySize
                        for (let i = 0; i < data.length; i++) {
                            const s = data[i]
                            let a = tile.index === 0 ? s.cpu / 100 : s.ram / 100
                            let b = 0
                            if (tile.index === 2) {
                                if (root.signalMode) {
                                    a = s.signal === null ? 0 : s.signal / 100
                                } else {
                                    const total = s.rx + s.tx
                                    const fraction = total > 0 ? Math.max(0, total - floorRate) / total : 0
                                    a = s.rx * fraction / span
                                    b = s.tx * fraction / span
                                }
                            }
                            const x = (root.historySize - data.length + i) * step
                            const ah = Math.max(0, Math.min(1, a)) * height
                            const bh = Math.max(0, Math.min(1 - a, b)) * height
                            ctx.fillStyle = tile.primaryColor
                            ctx.fillRect(x, height - ah, Math.ceil(step), ah)
                            ctx.fillStyle = tile.secondaryColor
                            ctx.fillRect(x, height - ah - bh, Math.ceil(step), bh)
                        }
                    }
                }
                Rectangle {
                    objectName: "graphCaption"
                    visible: root.showLabels
                    x: 2; y: 2
                    width: caption.implicitWidth + 4
                    height: caption.implicitHeight + 2
                    color: Qt.alpha(Color.background, 0.82)
                    Text {
                        id: caption
                        anchors.centerIn: parent
                        text: {
                            const label = tile.index === 0 ? "CPU" : tile.index === 1 ? "RAM" : root.signalMode ? "WIFI" : "NET"
                            if (root.unavailable) return label + " ·"
                            if (root.vertical) return label
                            if (tile.index === 0) return label + " " + Math.round(root.latest.cpu) + "%"
                            if (tile.index === 1) return label + " " + Math.round(root.latest.ram) + "%"
                            return label + (root.latest.signal !== null ? " " + root.latest.signal + "%" : "")
                        }
                        color: Color.foreground
                        font.family: Style.fontFamily
                        font.pixelSize: Math.max(8, Math.min(10, root.tileHeight * 0.36))
                        textFormat: Text.PlainText
                    }
                }
                WidgetButton {
                    anchors.fill: parent
                    bar: root.bar
                    hasVisualContent: true
                    labelVisible: false
                    pressable: false
                    tooltipText: root.tip(tile.index)
                }
            }
        }
    }
}
