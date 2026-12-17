const assert = require('node:assert/strict')
const { readFileSync } = require('node:fs')
const { join } = require('node:path')
const { test } = require('node:test')

const qml = readFileSync(join(__dirname, '..', 'Widget.qml'), 'utf8')
const body = qml.match(/^(\s*)onPaint: \{\n([\s\S]*?)^\1\}/m)[2]
const paint = new Function('root', 'tile', 'getContext', 'width', 'height', body)

function bars(pairs, netFloorKiB = 1, signalMode = false, index = 2) {
    const samples = pairs.map(([rx, tx]) => ({ rx, tx, cpu: 30, ram: 60, signal: 40 }))
    const heights = []
    const context = { clearRect() {}, fillRect(x, y, width, height) { heights.push(height) } }
    paint({ samples, netFloorKiB, signalMode, historySize: 60 }, { index }, () => context, 60, 120)
    return heights
}

test('combined traffic at or below the floor draws flat', () => {
    assert.deepEqual(bars([[512, 0], [512, 512], [0, 0]]), [0, 0, 0, 0, 0, 0])
})

test('combined traffic above the floor keeps its RX/TX proportions', () => {
    assert.deepEqual(bars([[640, 640], [1536, 512]]), [15, 15, 90, 30])
})

test('equal adjusted peaks reach the same height regardless of direction', () => {
    assert.deepEqual(bars([[4096, 0], [2048, 2048], [0, 4096]]), [120, 0, 60, 60, 0, 120])
})

test('a below-floor sample does not change neighboring bars', () => {
    assert.deepEqual(bars([[3000, 0], [2000, 2000]], 4), [0, 0, 0, 0])
    assert.deepEqual(bars([[10000, 0], [2000, 2000], [0, 7048]], 4), [120, 0, 0, 0, 0, 60])
})

test('zero floor preserves the legacy canvas scale', () => {
    assert.deepEqual(bars([[512, 0], [2048, 2048], [0, 8192]], 0), [7.5, 0, 30, 30, 0, 120])
    assert.deepEqual(bars([[512, 0]], 0), [60, 0])
})

test('CPU, RAM, and signal ignore the traffic floor', () => {
    const pair = [[4096, 4096]]
    assert.deepEqual(bars(pair, 8, false, 0), [36, 0])
    assert.deepEqual(bars(pair, 8, false, 1), [72, 0])
    assert.deepEqual(bars(pair, 8, true), [48, 0])
})
