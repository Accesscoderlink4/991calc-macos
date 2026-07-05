# Changelog

## 1.1.2

- Fixed and regression-tested complex impedance expressions such as `1÷(0.004+0.0533i)`.
- Complex answers are now kept as reusable complex literals internally instead of `[object Object]`.
- Added a Node-based calculator regression test and wired it into the build script.

## 1.1.1

- Fixed S⇔D (fraction/decimal toggle) dropping denominator when converting fraction back to decimal (e.g. "49/40" → "49" instead of "1.225").
- Toggle now correctly converts in both directions: decimal ↔ fraction.

## 1.1.0

- Renamed project to `991Calc for macOS`.
- Added native Apple Silicon AppKit/WebKit wrapper.
- Added natural fraction input and display.
- Improved window scaling so the full calculator remains visible.
- Replaced app icon with rounded macOS icon artwork.
- Added GitHub-ready documentation, build script, and Pages landing page.
