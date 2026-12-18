# Callbacks, Closures, Memoization, and call / apply / bind

Order: [Callbacks](#1-callbacks) -> [Closures](#2-closures) -> [Memoization](#3-memoization) -> [call / apply / bind](#4-call-apply-and-bind).

---

## 1. Callbacks

A callback is a function passed as an argument to another function, which calls it after its own work is done (or when an event happens). Common for async work: DB access, API calls, file reading, image downloading, timers, events.

> Correction: The receiving function decides when to call it: synchronously (`calculate` below, `map`) or later (`setTimeout`).

```js
function calShow(some) {
    console.log(some);
}

function calculate(num1, num2, calShow) {
    const num = num1 + num2;
    calShow(num);
}
calculate(10, 20, calShow); // 30

// Callback with setTimeout (asynchronous)
setTimeout(() => {
    console.log("Will run after 5 second:");
}, 5 * 1000);

// Callback passed to another function
function x(y) {
    console.log("X is called");
    y();
}

x(function y() {
    console.log("Function y is called");
});

// Output:
// 30
// X is called
// Function y is called
// Will run after 5 second:   (after 5 seconds)
```

> Correction: The source output missed the first line, `30`, from `calculate`.

- Execution is asynchronous: `x` and `y` do not wait for `setTimeout`.
- **How it works:** functions are first-class values. When the timer ends, the callback goes to the task queue; the event loop runs it only when the call stack is empty.
- **Gotcha:** the delay is a minimum. `setTimeout(fn, 0)` still runs after all synchronous code.

### Why use callbacks

- Asynchronous programming: API calls, file reads, timers.
- Event handling (`click`, `change`, `submit`).
- Code reuse and modularization.
- Higher Order Functions (`map`, `filter`, `reduce`) and Promises (`.then`, `.catch`).
- Error handling (Node.js error-first style: `(err, data) => {}`).

### Callbacks and the main thread

- Callbacks run on the main thread; a blocking callback freezes the UI.
- Event listeners use memory; remove them when not needed (`removeEventListener`).

### Why callbacks are needed (async order)

```js
function firstFunction() {
    setTimeout(() => {
        console.log("First function is called after 2 second");
    }, 2000);
}

function secondFunction() {
    console.log("Second function called");
}

firstFunction();
secondFunction();
// Second function called
// First function is called after 2 second
```

JavaScript does not wait for async operations. To force the order, pass `secondFunction` as a callback and call it inside the timer:

```js
function firstFunction(callback) {
    setTimeout(() => {
        console.log("First function is called after 2 second");
        callback();
    }, 2000);
}
firstFunction(secondFunction);
// First function is called after 2 second
// Second function called
```

### Callback Hell ("Pyramid of Doom")

Deeply nested callbacks: hard to read, debug, and maintain; an error in one level affects the others.

```js
async1(function () {
    async2(function () {
        async3(function () {
            async4(function () {
                async5(function () {
                    async6(function () {
                        // deeply nested callbacks
                    });
                });
            });
        });
    });
});

// Callback inside callback (sequential execution)
loadScript("/script1.js", function (script) {
    console.log("first script is loaded");

    loadScript("/script2.js", function (script) {
        console.log("second script is loaded");

        loadScript("/script3.js", function (script) {
            console.log("third script is loaded");
            // all scripts loaded
        });
    });
});
```

> Correction: `async1`...`async6` and `loadScript` are not defined (pseudo-code). Running `callbacks.js` throws `ReferenceError: async1 is not defined`, which stops Node before either timer prints.

- **Interview point:** callbacks also cause *inversion of control* (you trust other code to call yours correctly). Promises and `async` / `await` fix both problems.

---

## 2. Closures

A closure is a function plus the lexical environment where it was declared. The inner function can access (1) its own scope, (2) the outer function's variables, (3) global variables. It is created every time a function is created, and is what makes returned functions useful.

> Correction: Every function forms a closure, not only nested ones; nesting just makes it visible.

```js
function Welcome(name) {
    var greetingInfo = function (message) {
        console.log(message + " " + name);
    };
    return greetingInfo;
}

var myFunction = Welcome("Ravi");
myFunction("Hello");   // Hello Ravi
myFunction("Welcome"); // Welcome Ravi
```

`greetingInfo` keeps access to `name` even after `Welcome` has returned.

![Closure scope chain](./closure-scope-chain.svg)

- **How it works:** each function keeps a hidden link (`[[Environment]]`) to the scope where it was written. Lookup walks this chain outward; the linked scope is not garbage-collected while the function is reachable.

### Example 1

```js
function x() {
    var a = 10; // lexical scope of y()
    function y() {
        console.log("Value of a:", a);
    }
    y();
}
x(); // Value of a: 10
```

### Example 2 (reference behavior)

```js
function x() {
    var a = 7;
    function y() {
        console.log(a); // reference to 'a'
    }
    a = 100;
    return y;
}

var z = x();
console.log(z); // [Function: y]
z(); // 100
```

- **Gotcha:** a closure holds a *reference* to the variable, not a copy, so it prints `100`.

> Correction: `closure.js` declares `function x` four times in one file. Hoisting makes every `x()` run the last one, so `z` is `undefined` and `z()` throws `TypeError: z is not a function`. Run each example alone or rename them.

### Uses

Module design, currying, memoization, keeping state in async code, `setTimeout`, iterators.

```js
// Data hiding with a closure
function createCounter() {
    let count = 0;
    return { inc: () => ++count, get: () => count };
}
const counter = createCounter();
counter.inc();
counter.get();  // 1
counter.count;  // undefined
```

### var in a loop: problem and fixes

```js
// Problem with var
function x() {
    for (var i = 0; i <= 10; i++) {
        setTimeout(() => {
            console.log(i);
        }, 1000 * i);
    }
}
x(); // 11 printed 11 times (all callbacks share the same i)

// Solution using let
function x() {
    for (let i = 0; i <= 10; i++) {
        setTimeout(() => {
            console.log(i);
        }, 1000 * i);
    }
}
x(); // 0 1 2 ... 10 (new i for each iteration)

// Solution using closure with var
function x() {
    for (var i = 0; i <= 10; i++) {
        function p(i) {
            setTimeout(() => {
                console.log(i);
            }, 1000 * i);
        }
        p(i);
    }
}
x(); // 0 1 2 ... 10 (each p(i) call gets its own copy of i)
```

![var vs let in a loop](./var-vs-let-loop.svg)

| `var` | `let` / `const` |
|---|---|
| Function-scoped, one `i` for the loop | Block-scoped, new `i` per iteration |
| Hoisted as `undefined` | Hoisted, but in the Temporal Dead Zone |

### Pros and cons

| Advantages | Disadvantages |
|---|---|
| Data hiding and encapsulation | More memory (closed-over variables stay alive) |
| Memoization | Memory leaks if not handled (e.g. forgotten listeners) |

### Key notes

- Closure = function bundled with its lexical environment; gives access to outer scope variables.
- Variables created without `var` / `let` / `const` become global.

> Correction: Only in non-strict mode; in strict mode `zz = 5` throws `ReferenceError`.

---

## 3. Memoization

An optimization technique (from functional programming) that caches results: arguments are cache keys; if the result is cached, return it, otherwise compute, store, and return. Best for pure functions.

```js
const memoizAddition = () => {
    let cache = {}; // stores previously computed results

    return (value) => {
        if (value in cache) {
            console.log("Fetching from cache");
            // Bracket notation used because the key is in a variable
            return cache[value];
        } else {
            console.log("Calculating result");
            let result = value + 20;
            cache[value] = result;
            return result;
        }
    };
};

// Returned memoized function
const addition = memoizAddition();

console.log(addition(20)); // 40 -> calculated
console.log(addition(20)); // 40 -> cached
```

> Correction: Brackets are needed because the key is a variable (`cache.value` means the key `"value"`), not "because keys are numbers"; object keys are strings, so `20` is stored as `"20"`.

- **How it works:** `cache` is private, kept alive by the closure.
- **Gotchas:** `addition(20)` and `addition("20")` share one entry; `in` checks the prototype chain, so `addition("toString")` returns the built-in function. Use `new Map()` (`has` / `get` / `set`) to avoid both.
- **Complexity:** O(1) average lookup; memoized Fibonacci drops from O(2^n) to O(n) time, using O(n) memory.

---

## 4. call, apply, and bind

Functions are objects; `call()`, `apply()`, and `bind()` come from `Function.prototype`. They are used to set `this` explicitly, borrow functions from other objects, and control how and when a function runs. For a normal function, `this` depends on how it is called.

```js
const person = {
    name: "Ravi",
    email: "ravi@getnada.com",
    address: "India",
};

function greet(message, punctuation) {
    console.log(`Hello ${this.name}, ${message}${punctuation}`);
}
```

### call(): runs now, `this` first, then arguments one by one (known arguments)

```js
greet.call(person, "How are you", "?"); // Hello Ravi, How are you?

// Function borrowing
const person2 = { name: "Sumit" };
greet.call(person2, "Good morning", "!"); // Hello Sumit, Good morning!

const user = {
    name: "Admin",
};

function printRole(role) {
    console.log(`${this.name} has role ${role}`);
}

printRole.call(user, "SuperUser"); // Admin has role SuperUser
```

> Correction: The source calls the last example "inheritance-like"; it is only borrowing. The inheritance use is `Parent.call(this, args)` inside a child constructor.

### apply(): runs now, `this` first, then one array of arguments (arguments already in an array)

```js
greet.apply(person, ["How are you", "?"]); // Hello Ravi, How are you?

const numbers = [10, 20, 30, 40];
const maxValue = Math.max.apply(null, numbers);
console.log(maxValue); // 40

function sum(a, b, c) {
    return a + b + c;
}
console.log(sum.apply(null, [1, 2, 3])); // 6
```

- Modern alternative (ES2015 spread): `Math.max(...numbers)`.
- **Gotcha:** with `null` as `this`, non-strict mode uses `globalThis`.

### bind(): does not run; returns a new function with fixed `this` (callbacks, event handlers, async code)

```js
const boundGreet = greet.bind(person);
boundGreet("Nice to meet you", "!"); // Hello Ravi, Nice to meet you!

// Partial arguments
const greetWithMessage = greet.bind(person, "How are you");
greetWithMessage("?"); // Hello Ravi, How are you?
```

> Correction: This is partial application (fix some arguments now), not currying (`f(a)(b)`).

- **Gotchas:** a bound function cannot be re-bound (`greet.bind(a).call(b)` uses `a`); arrow functions ignore the `this` passed to all three.

### Real-world example: event handler

Without `bind`, `this` in a normal-function handler is the button element; with `bind` it is the object we want.

```js
const buttonHandler = {
    name: "Ravi",
    handleClick: function () {
        console.log("Clicked by", this.name);
    },
};

// Simulating event callback
const clickFn = buttonHandler.handleClick.bind(buttonHandler);
clickFn(); // Clicked by Ravi
```

- **Gotcha:** `const f = buttonHandler.handleClick; f();` loses `this` (method detached from its object): `Clicked by undefined` in Node, `Clicked by ` in a browser (`window.name` is `""`), and a `TypeError` in strict mode.

### call vs apply vs bind

| Feature | `call` | `apply` | `bind` |
|---|---|---|---|
| Execution | Immediate | Immediate | Deferred |
| Arguments | Comma-separated | Array | Partial / later |
| Returns | Function result | Function result | New function |
| Use case | Known args | Args in array | Callbacks, async |

### Interview summary

- `call`: run now with a given `this` and known arguments.
- `apply`: same, but arguments are dynamic or already in an array.
- `bind`: reusable function with fixed `this`, for callbacks, event handlers, and async flows.
- In React / JS apps, `bind` prevents `this` loss in callbacks; `call` / `apply` serve utilities and function borrowing.

> Correction: In React, `bind` matters only in class components; function components with hooks have no `this`.
