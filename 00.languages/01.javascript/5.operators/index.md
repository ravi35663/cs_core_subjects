# Operators, JSON, Errors and Race Conditions

1. [Operators](#1-operators) (`operator.js`)
2. [JSON](#2-json) (`json.js`)
3. [Error Handling](#3-error-handling) (`error.js`)
4. [Race Conditions](#4-race-conditions) (`race-condition.ts`)

---

## 1. Operators

### `!!` (double not)

Converts any value to a boolean. It is just two `!` operators, same as `Boolean(value)`.

```js
let isIE8 = false;
isIE8 = !!navigator.userAgent.match(/MSIE 8\.0/);
console.log(isIE8); // true or false

console.log(navigator.userAgent.match(/MSIE 8\.0/)); // without !!: Array or null
```

- Falsy (only 8): `false`, `0`, `-0`, `0n`, `""`, `null`, `undefined`, `NaN`. Everything else is truthy.
- Gotcha: `!!"0"`, `!![]`, `!!{}` are all `true`.

> Correction: `navigator` exists only in the browser (Node throws `ReferenceError`). In `/MSIE 8.0/` the `.` matches any character; use `/MSIE 8\.0/`.

### `delete`

Removes a property from an object.

```js
var user = { name: "John", age: 20 };
delete user.age;
console.log(user); // { name: "John" }
```

- Returns `true` (even if the property did not exist). Cannot delete variables or frozen properties.
- On arrays, `delete arr[i]` leaves a hole; length stays the same. Use `splice`.

### `typeof`

Returns the type of a value as a string.

```js
typeof "John Abraham"; // "string"
typeof (1 + 2);        // "number"
typeof [1, 2, 3];      // "object"  -> use Array.isArray() for arrays
```

- Gotchas: `typeof null` -> `"object"`, `typeof NaN` -> `"number"`, `typeof function(){}` -> `"function"`, `typeof undeclaredVar` -> `"undefined"` (no error).

### `undefined` and `null`

```js
var user;
console.log(typeof user); // "undefined"
user = undefined;

var user = null;
console.log(typeof user); // "object"
```

> Correction: in the source, `user` was already `{ name: "John" }`. `var user;` does not reset it, so there it prints `"object"`. The first example works only on its own.

| `undefined` | `null` |
| --- | --- |
| Declared but not assigned | Assigned on purpose |
| `typeof` -> `"undefined"` | `typeof` -> `"object"` (historic bug; really its own type) |
| Variable exists, has no value | Absence of a value |
| `undefined + 1` -> `NaN` | `null + 1` -> `1` |

> Correction: `undefined` does not mean the variable is missing. A never-declared variable throws `ReferenceError`.

- `null == undefined` is `true`; `null === undefined` is `false`.
- Default parameters apply for `undefined`, not `null`.

### `eval`

Runs a string as JavaScript code.

```js
console.log(eval("1 + 2")); // 3
var a = 10;
var b = 20;
console.log(eval("a+b")); // 30
```

- Avoid it: security risk (code injection), slow, hard to debug.

### Rest parameter (`...args`)

Collects any number of arguments into a real array.

```js
function sum(...args) {
    let total = 0;
    for (const i of args) {
        total += i;
    }
    return total;
}

console.log(sum(1, 2));          // 3
console.log(sum(1, 2, 3));       // 6
console.log(sum(1, 2, 3, 4));    // 10
console.log(sum(1, 2, 3, 4, 5)); // 15
```

> Correction: rest must be the last **parameter**, and only one is allowed. `function f(...a, b) {}` is a `SyntaxError`.

- Unlike `arguments`, it is a real array and works in arrow functions.

### Spread (`...`)

Expands an array, string or object into single elements.

```js
function calculateSum(x, y, z) {
    return x + y + z;
}
const numbers = [1, 2, 3];
console.log(calculateSum(...numbers)); // 6
```

- `[..."hi"]` -> `["h", "i"]`; `{ ...{ a: 1 }, b: 2 }` -> `{ a: 1, b: 2 }`.
- Shallow copy only: nested objects are shared.
- Rest collects values (parameters); spread expands them (calls, literals).

### Unary plus (`+`)

Converts a value to a number, same as `Number(value)`.

```js
var x = "100";
var y = +x;
console.log(typeof x, typeof y); // string number

var a = "Hello";
var b = +a;
console.log(typeof a, typeof b, b); // string number NaN
```

- Gotchas: `+""` -> `0`, `+null` -> `0`, `+true` -> `1`, `+[]` -> `0`, `+undefined` -> `NaN`, `+{}` -> `NaN`.

### Comma operator

Evaluates each expression and returns the last one.

```js
var x = 1;
x = (x++, x);
console.log(x); // 2

x = (x++, x + 2);
console.log(x); // 5   (x++ makes x 3, then 3 + 2)
```

- Parentheses are needed: `=` binds tighter than `,`.

Use it where one expression is expected but you need several:

```js
for (var a = 0, b = 10; a <= 10; a++, b--); // only updates a and b

function incrementValue(value) {
    return (value += 10), value;
}
console.log(incrementValue(10)); // 20
```

- The comma in `var a = 0, b = 10` is a declaration separator, not the comma operator.

---

## 2. JSON

### What and why

- JSON (JavaScript Object Notation): a lightweight, text-based data-interchange format, based on JS object syntax.
- Popularized by Douglas Crockford. Extension `.json`, MIME type `application/json`.
- Browser and server exchange text, and JSON is text, light, and works in any language.

### Rules (stricter than JS objects)

- Keys and strings in **double quotes**.
- Values: string, number, boolean, `null`, object, array.
- No trailing commas, comments, `undefined`, functions, `NaN`/`Infinity`.

```js
JSON.parse('{name:"a"}'); // SyntaxError (key not quoted)
JSON.parse('{"a":1,}');   // SyntaxError (trailing comma)
```

### `JSON.parse` and `JSON.stringify`

```js
JSON.parse(text);         // JSON string -> JS value (invalid input throws SyntaxError)
JSON.stringify(object);   // JS value -> JSON string (used before sending data)
```

> Correction: these are syntax templates. `text` and `object` are not defined, so running them throws `ReferenceError`.

```js
const obj = { name: "ravi", age: 25 };

const stringifyJson = JSON.stringify(obj);
console.log(stringifyJson);    // {"name":"ravi","age":25}
console.log(stringifyJson[0]); // {   (it is a string)

const parsedObj = JSON.parse(stringifyJson);
console.log("parsedObj", parsedObj); // parsedObj { name: 'ravi', age: 25 }
console.log(parsedObj.name);         // ravi
```

### Gotchas

```js
JSON.stringify({ u: undefined, f() {}, n: NaN, d: new Date(0), arr: [undefined] });
// {"n":null,"d":"1970-01-01T00:00:00.000Z","arr":[null]}
JSON.stringify({ a: 1 }, null, 2); // pretty print
```

- `undefined`, functions and Symbols are dropped (in arrays they become `null`). `NaN` becomes `null`. A `Date` becomes a string.
- Circular references and `BigInt` throw `TypeError`.
- For deep copies, prefer `structuredClone(x)` over `JSON.parse(JSON.stringify(x))`.

### `structuredClone` (deep copy)

A built-in function (browsers, Node 17+) that makes a **deep copy**: nested objects are copied too, not shared.

Why: spread and `Object.assign` copy only the top level, so changing a nested value changes the original.

```js
const original = { a: { b: 1 } };

const shallow = { ...original };
shallow.a.b = 2;
console.log(original.a.b); // 2  (nested object is shared)

const deep = structuredClone(original);
deep.a.b = 99;
console.log(original.a.b); // 2  (unchanged)
```

Why not `JSON.parse(JSON.stringify(x))`: JSON loses types and fails on cycles.

```js
const data = { d: new Date(0), m: new Map([["a", 1]]), u: undefined };

JSON.parse(JSON.stringify(data));
// { d: '1970-01-01T00:00:00.000Z', m: {} }  -> Date is a string, Map is empty, u is gone

const copy = structuredClone(data);
copy.d instanceof Date; // true
copy.m.get("a");        // 1
"u" in copy;            // true

const obj = { name: "x" };
obj.self = obj;                 // circular reference
structuredClone(obj).self;      // works (JSON.stringify throws TypeError)
```

| Can copy | Cannot copy |
| --- | --- |
| Primitives, plain objects, arrays | Functions (throws `DataCloneError`) |
| `Date`, `Map`, `Set`, `RegExp` | DOM nodes |
| Typed arrays, `ArrayBuffer`, `Error` | Class prototypes: `structuredClone(new P()) instanceof P` -> `false` |
| Circular references | Getters/setters (only their current value is copied) |

```js
structuredClone({ f() {} }); // DataCloneError: functions cannot be cloned
```

- When to use: deep-copying plain data (state, config, API responses). For class instances with methods, write your own copy method.

---

## 3. Error Handling

Errors come from bad input, unexpected behavior, network issues, and so on. JavaScript has several ways to handle them.

### 1) `try...catch`

Put risky code in `try`; handle the error in `catch`.

```js
try {
    // Code that may throw an error
} catch (error) {
    // Error handling logic
}
```

- Catches **synchronous** errors only. An error thrown later in a `setTimeout` callback is not caught. For promises, use `await` inside `try`, or `.catch()`.

### 2) Throwing custom errors

Throw on purpose for known failure cases.

```js
function divide(a, b) {
    if (b === 0) {
        throw new Error("Cannot divide by zero");
    }
    return a / b;
}

try {
    console.log(divide(10, 0));
} catch (error) {
    console.log(error.message); // Cannot divide by zero
}
```

- `10 / 0` does not throw in JS; it returns `Infinity`. That is why we throw manually.
- Always throw an `Error` object (not a string) to get `message` and `stack`.

### 3) Error types

Built-in types let you handle specific cases.

> Correction: the source only listed the types; meaning and examples added.

| Type | When | Example |
| --- | --- | --- |
| `Error` | Base type | `new Error("msg")` |
| `SyntaxError` | Invalid code or JSON | `JSON.parse("{")` |
| `TypeError` | Wrong type | `null.x` |
| `ReferenceError` | Undeclared variable | `undefinedVar` |
| `RangeError` | Value out of range | `new Array(-1)` |
| `URIError` | Bad URI | `decodeURIComponent("%")` |
| `AggregateError` | Many errors | `Promise.any` when all reject |

```js
try {
    null.x;
} catch (error) {
    if (error instanceof TypeError) console.log("Type problem:", error.message);
    else throw error; // re-throw what you do not handle
}
```

### 4) `finally`

Optional. Runs whether or not an error happened; used for cleanup.

```js
try {
    divide(10, 2);
} catch (error) {
    console.log(error.message);
} finally {
    console.log("Cleanup completed"); // Cleanup completed
}
```

- Gotcha: `finally` runs even after `return`, and a `return` inside `finally` wins: `try { return 1 } finally { return 2 }` -> `2`.

### 5) Error event handler (browser)

Catches uncaught errors in the browser.

```js
window.onerror = function (message, source, line, column, error) {
    // Error handling logic
};
```

- Promise rejections need `window.addEventListener("unhandledrejection", ...)`. In Node, use `process.on("uncaughtException")`.

> Correction: `window` and `document` exist only in the browser. Under Node, `error.js` stops here, so the examples below never run.

### Practical example

```js
const safeDivide = (a, b) => {
    if (b == 0) {
        throw new Error("Cannot divide by 0");
    }
    return a / b;
};

document.querySelector("#button").addEventListener("click", () => {
    try {
        safeDivide(10, 0);
    } catch (error) {
        console.log("Error is:", error.message); // Error is: Cannot divide by 0
    }
});
```

- `b == 0` is loose: `"0"` and `""` also throw. Prefer `===`.
- `try` must be inside the handler; wrapping `addEventListener` would not catch errors thrown when the click happens later.

### Custom error class

Extend `Error` for domain-specific errors.

```js
class ValidationError extends Error {
    constructor(message) {
        super(message);
        this.name = "ValidationError"; // otherwise name stays "Error"
    }
}

try {
    throw new ValidationError("Invalid data provided");
} catch (error) {
    console.log(error.name + ": " + error.message); // ValidationError: Invalid data provided
}
```

### Creating an error object

```js
const err = new Error("Some message");
console.log(err.name);    // Error
console.log(err.message); // Some message
console.log(err.stack);   // stack trace
```

- Creating an error does not throw it; you still need `throw err`.
- ES2022: `new Error("Save failed", { cause: originalError })` wraps a lower-level error.

---

## 4. Race Conditions

### Definition

- A race condition happens when async operations read and change shared data, and the result depends on the order they run in.
- JS is single-threaded, but async tasks interleave: a function pauses at each `await`, other code runs and changes the data, and the value it read earlier is now stale.

### Problem example

```ts
let counter = 0;

async function increment() {
    const current = counter;   // read
    await Promise.resolve();   // pause
    counter = current + 1;     // write
}

increment();
increment();

setTimeout(() => {
    console.log("Wrong counter value:", counter); // 1 (expected 2)
}, 0);
```

Both calls read `0`, both write `1`, and one update is lost.

![Race condition timeline: without a lock vs with a mutex](./race-condition-timeline.svg)

- `setTimeout(..., 0)` runs after all pending promise callbacks, so both increments are done by then.

### Solution 1: Serialize with `await`

```ts
let safeCounter = 0;

async function safeIncrement() {
    safeCounter++;
}

(async () => {
    await safeIncrement();
    await safeIncrement();
    console.log("Safe counter:", safeCounter); // 2
})();
```

> Correction: this `safeIncrement` has no `await`, so it gives 2 even without serializing. The real fix is to let each read-await-write call finish before starting the next:

```ts
async function safeIncrement() {
    const current = safeCounter;
    await Promise.resolve();
    safeCounter = current + 1;
}
// awaited one after another, as above -> 2
```

- Or avoid holding a value across `await`: `await something(); counter++;`.

### Solution 2: Mutex (lock)

Only one caller enters the critical section; the others wait in a queue.

```ts
class Mutex {
    private locked = false;
    private queue: (() => void)[] = [];

    async lock(): Promise<() => void> {
        return new Promise(resolve => {
            if (!this.locked) {
                this.locked = true;
                resolve(this.unlock.bind(this));
            } else {
                this.queue.push(() => resolve(this.unlock.bind(this)));
            }
        });
    }

    private unlock() {
        if (this.queue.length > 0) {
            const next = this.queue.shift();
            next && next();
        } else {
            this.locked = false;
        }
    }
}

const mutex = new Mutex();
let lockedCounter = 0;

async function lockedIncrement() {
    const unlock = await mutex.lock();
    try {
        const current = lockedCounter;
        await Promise.resolve();
        lockedCounter = current + 1;
    } finally {
        unlock();
    }
}

lockedIncrement();
lockedIncrement();

setTimeout(() => {
    console.log("Mutex counter:", lockedCounter); // 2
}, 0);
```

- `lock()` resolves at once if free; otherwise it queues the caller.
- `unlock()` hands the lock to the next waiter, or frees it when the queue is empty.
- `.bind(this)` keeps `this` correct when `unlock` is called as a plain function.
- `unlock()` in `finally` releases the lock even on error; otherwise later callers wait forever (deadlock). Call it exactly once.
- `queue.shift()` is O(n); a linked-list queue makes it O(1).

### Key takeaways

- Caused by async interleaving, not multiple threads.
- Shared mutable state is the root cause.
- Prevent with sequencing (`await`) or locking (mutex).
- Real cases: out-of-order search responses (`AbortController`), double form submits, read-modify-write in a database (transactions).

> Interview one-liner: "A race condition occurs when async operations access shared state and the result depends on execution order."
