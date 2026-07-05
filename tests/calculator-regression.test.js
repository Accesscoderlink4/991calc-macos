const fs = require("fs");
const vm = require("vm");
const path = require("path");

const root = path.resolve(__dirname, "..");
const htmlPath = path.join(root, "991Calc for macOS.app", "Contents", "Resources", "index.html");
const html = fs.readFileSync(htmlPath, "utf8");
const script = html.match(/<script>([\s\S]*)<\/script>/)[1] + "\nglobalThis.__C = C;";

const elements = new Map();
function element(id) {
  if (!elements.has(id)) {
    elements.set(id, {
      id,
      style: {},
      classList: { add() {}, remove() {}, toggle() {} },
      textContent: "",
      innerHTML: "",
      value: "",
    });
  }
  return elements.get(id);
}

const context = {
  console,
  Math,
  Error,
  Function,
  parseFloat,
  parseInt,
  isNaN,
  isFinite,
  String,
  Number,
  Array,
  setTimeout() {},
  document: {
    getElementById: element,
    querySelectorAll() { return []; },
    addEventListener() {},
  },
};

vm.createContext(context);
vm.runInContext(script, context);

const C = context.__C;

function assertNear(actual, expected, label) {
  if (Math.abs(actual - expected) > 1e-9) {
    throw new Error(`${label}: expected ${expected}, got ${actual}`);
  }
}

function press(keys) {
  for (const key of keys) C.key(key);
}

const impedanceInverse = C.evalCx("1÷(0.004+0.0533𝒊)");
assertNear(impedanceInverse.re, 1.4001239109661205, "impedance inverse real");
assertNear(impedanceInverse.im, -18.656651113623557, "impedance inverse imaginary");

press(["AC", "1", "÷", "(", "0", ".", "0", "0", "4", "+", "0", ".", "0", "5", "3", "3", "i", ")", "="]);
if (C.res === "Math ERROR") {
  throw new Error("button sequence for 1÷(0.004+0.0533i) returned Math ERROR");
}
if (!C.res.includes("1.400123911") || !C.res.includes("18.65665111")) {
  throw new Error(`unexpected impedance inverse display result: ${C.res}`);
}
if (C.buf.includes("[object Object]")) {
  throw new Error("complex answer buffer should remain reusable, not [object Object]");
}

press(["×", "2", "="]);
if (C.res === "Math ERROR") {
  throw new Error("complex answer should be reusable in the next operation");
}

console.log("calculator regression tests passed");
