# Variables, Scope and Hoisting

Function types: [functions.md](functions.md). Classes: [classes.md](classes.md).

Contents: [var, let, const](#var-vs-let-vs-const) | [Global variables](#global-variables) | [Hoisting](#hoisting) | [TDZ](#temporal-dead-zone-tdz) | [undefined vs not defined](#undefined-vs-not-defined) | [Switch](#switch-redeclaration) | [IIFE](#iife-immediately-invoked-function-expression) | [NaN checks](#nan-isnan-and-isfinite)

## var vs let vs const

| | `var` | `let` | `const` |
|---|---|---|---|
| Scope | Function / global | Block | Block |
| Hoisted | Yes, initialized with `undefined` | Yes, not initialized (TDZ) | Yes, not initialized (TDZ) |
| Redeclare in same scope | Yes | `SyntaxError` | `SyntaxError` |
| Reassign | Yes | Yes | `TypeError` |
| Initial value required | No | No | Yes (`const y;` is a `SyntaxError`) |

- **When to use:** `const` by default, `let` when you must reassign, avoid `var`.

### Block scope (let)

`let` exists only inside its `{}`. This prevents accidental overwrites.

```js
let counter = 30;
if (counter === 30) {
    let counter = 31; // a different variable
    console.log(counter); // 31
}
console.log(counter); // 30
```

### Function scope (var) vs block scope (let)

```js
function userDetails(username) {
    if (username) {
        console.log(salary); // undefined
        console.log(age);    // ReferenceError: Cannot access 'age' before initialization

        let age = 30;
        var salary = 10000;
    }
    console.log(salary); // 10000
    console.log(age);    // ReferenceError: age is not defined
}
userDetails("John");
```

> Correction: The first `ReferenceError` stops the function, so the last two lines never run. Remove the first `console.log(age)` to see `10000` and then the second error.

> Added: The `var` loop gotcha. `var` shares one `i`; `let` creates a new one per iteration.

```js
for (var i = 0; i < 3; i++) setTimeout(() => console.log(i)); // 3 3 3
for (let j = 0; j < 3; j++) setTimeout(() => console.log(j)); // 0 1 2
```

### const and mutation

> Added: `const` blocks reassignment, not mutation.

```js
const user = { age: 1 };
user.age = 2; // allowed; use Object.freeze(user) to block it (shallow)
console.log(user); // { age: 2 }
user = {};    // TypeError: Assignment to constant variable.
```

## Global Variables

Accessible throughout the program.

```js
msg = "Hello"; // no var / let / const: becomes global (bad practice)
console.log("Message:", msg); // Message: Hello

var name;

function myName() {
    var name = "Ravi"; // function-scoped variable
    console.log("My name is:", name);
}

console.log("Name before calling myName:", name); // undefined (declared, not assigned)
myName();                                         // My name is: Ravi
console.log("Name after calling myName:", name);  // undefined (function scope not leaked)
```

> Correction: A missing `var`/`let`/`const` creates a global only in sloppy mode. In strict mode, ES modules and class bodies it throws `ReferenceError: msg is not defined`.

> Correction: In a browser script, top-level `var name` reuses the built-in `window.name`, which is always a string. The "before" and "after" lines then normally print an empty string, not `undefined` (browser-only, not verified by a run). Avoid `name` as a global.

- **How it works:** assignment looks up the scope chain. If no scope has the name, sloppy mode adds a property to the global object (`globalThis`).
- **Shadowing:** the inner `name` hides the outer one; the outer value is untouched.

> Added: Where a top-level declaration lives:

| Top-level code | Browser script | Node CommonJS file | ES module |
|---|---|---|---|
| `var x` | global, also `window.x` | local to the file | local to the file |
| `let x` / `const x` | global, not on `window` | local to the file | local to the file |
| `x = 1` (undeclared) | global, `window.x` | global, `globalThis.x` | `ReferenceError` |

### Problems with global variables

- Name conflicts between global and local variables.
- Harder debugging and testing.
- Unexpected side effects.

> Added: Avoid them with `const`/`let`, modules, and `"use strict"`.

## Hoisting

Declarations are available from the start of their scope; initializations are not hoisted.

```js
console.log(msg); // undefined
var msg = "Hoisted";

sayHello("Good morning"); // Good morning
function sayHello(text) {
    console.log(text);
}
```

> Correction: Code is not physically "moved to top". Before running a scope, the engine registers its declarations in memory, then runs the code line by line.

> Added: What is usable before its line:

| Declaration | Before its line |
|---|---|
| `function f() {}` | Fully usable |
| `var` | `undefined` |
| `let`, `const`, `class` | `ReferenceError` (TDZ) |

> Added: If a function and a `var` share a name, the function wins until the assignment runs:

```js
console.log(typeof foo); // function
var foo = 1;
function foo() {}
console.log(typeof foo); // number
```

### Function expression hoisting

The variable is hoisted by its own rule (`var` or `let`/`const`); the function value is not.

```js
console.log(getName()); // TypeError: getName is not a function
var getName = () => {
    console.log("My name is Sumit");
};
```

> Correction: "Function expressions are NOT hoisted" is half true. `var getName` is hoisted as `undefined`, so calling it gives `TypeError`. With `const`/`let` it is a `ReferenceError` (TDZ).

## Temporal Dead Zone (TDZ)

The time from entering the scope (hoisting) until the declaration line runs (initialization). It applies to `let`, `const` and `class`; access during it throws `ReferenceError`.

![var is undefined from scope start; let and const are in the TDZ until their declaration runs](hoisting-tdz.svg)

```js
function someMethod() {
    console.log(a); // undefined
    console.log(b); // ReferenceError: Cannot access 'b' before initialization

    var a = 1;
    let b = 2;
}
someMethod();
```

> Correction: `let`/`const` are not "always in TDZ". The TDZ ends when the declaration runs; `let u;` then gives `undefined`.

> Added: `typeof` is not safe inside the TDZ, and an inner `let` hides the outer variable from the start of the block:

```js
console.log(typeof notDeclared); // undefined (no error)

let z = 1;
{
    console.log(typeof z); // ReferenceError: Cannot access 'z' before initialization
    let z = 2;
}
```

## undefined vs not defined

| | Meaning | Reading it |
|---|---|---|
| `undefined` | Memory exists, value not assigned | Gives `undefined` |
| not defined | Never declared, no memory allocated | `ReferenceError: x is not defined` |

- **Gotcha:** the TDZ also throws `ReferenceError`, but with a different message: `Cannot access 'x' before initialization`.

## Switch Redeclaration

The whole `switch` body is one block, so declaring the same `let` in two cases is `SyntaxError: Identifier 'name' has already been declared`. Fix: give each case its own block.

```js
const x = 1;
switch (x) {
    case 0: { // without these braces: SyntaxError
        let name;
        break;
    }
    case 1: {
        let name;
        break;
    }
}
```

> Correction: The source never defines `x`, so even the fixed `switch` throws `ReferenceError`; `const x = 1` is added here. The `SyntaxError` is found at parse time, so nothing in the source file runs.

## IIFE (Immediately Invoked Function Expression)

Runs immediately. Used for data privacy.

```js
(function () {
    var message = "IIFE";
    console.log(message); // IIFE
})();
console.log(message); // ReferenceError: message is not defined
```

- **How it works:** the outer `()` make it an expression; the last `()` call it.
- **Gotcha:** a missing `;` on the line before makes JS call that value: `const n = 1` then `(function () {})()` gives `TypeError: 1 is not a function`.
- **When to use:** old code and top-level `await` in CommonJS. Otherwise modules and `{ let ... }` blocks give privacy.

## NaN, isNaN and isFinite

### NaN

Global property meaning "Not-a-Number". It indicates an invalid numeric result.

```js
console.log(Math.sqrt(-1));     // NaN
console.log(parseInt("Hello")); // NaN
```

> Added: Common interview outputs:

```js
console.log(typeof NaN);          // number
console.log(NaN === NaN);         // false (the only value not equal to itself)
console.log(Object.is(NaN, NaN)); // true
console.log([NaN].indexOf(NaN));  // -1   (uses ===)
console.log([NaN].includes(NaN)); // true
console.log(parseInt("12px"));    // 12   (parses until the first invalid character)
console.log(Number("12px"));      // NaN  (the whole string must be valid)
```

### isNaN and isFinite

- `isNaN`: `true` if the value becomes `NaN` after conversion to a number, else `false`.
- `isFinite`: `true` for a finite, legal number; `false` for `NaN`, `Infinity` and `-Infinity`.

> Correction: `isNaN` does not check "is this a valid number". It converts first, so `isNaN("12")` is `false` although `"12"` is a string.

> Added: `isFinite` converts first too. `Number.isNaN` and `Number.isFinite` do not, so prefer them.

| Value | `isNaN` | `Number.isNaN` | `isFinite` | `Number.isFinite` |
|---|---|---|---|---|
| `22`, `101` | `false` | `false` | `true` | `true` |
| `"12"`, `"101"` | `false` | `false` | `true` | `false` |
| `"Hello World"` | `true` | `false` | `false` | `false` |
| `NaN` | `true` | `true` | `false` | `false` |
| `Infinity`, `-Infinity` | `false` | `false` | `false` | `false` |
| `undefined` | `true` | `false` | `false` | `false` |
| `""`, `null` (become 0) | `false` | `false` | `true` | `false` |
