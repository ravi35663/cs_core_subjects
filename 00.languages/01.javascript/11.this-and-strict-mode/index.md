# `this` and Strict Mode

1. [Strict mode](#1-strict-mode)
2. [The `this` keyword](#2-the-this-keyword)
3. [`this` rules: call-time mental model](#3-this-rules-call-time-mental-model)
4. [Temporal (modern date/time API)](#4-temporal-modern-datetime-api)

## 1. Strict mode

### What it is
- Added in ES5 (2009). Turns on a restricted version of JavaScript.
- Blocks some unsafe actions and throws errors instead of failing silently.
- Turned on with the literal `"use strict"`.

### Why use it
- Cleaner, safer code. Bad syntax becomes real errors.
- Stops accidental global variables.
- Throws for:

| Action | Non-strict | Strict |
|---|---|---|
| Assign to undeclared variable (`x = 1`) | creates a global | `ReferenceError` |
| Assign to read-only property (`Object.freeze(o).a = 2`) | ignored | `TypeError` |
| Write to getter-only property | ignored | `TypeError` |
| `delete Object.prototype` | returns `false` | `TypeError` |
| Duplicate params `function f(a, a)`, `with`, octal `010` | allowed | `SyntaxError` |
| `this` in a plain call `f()` | global object | `undefined` |
| `f.call(5)` | `this` boxed to `Number {5}` | `this` is `5` |

> Correction: the source listed "using non-existing properties or objects" as an error. Reading a missing property (`({}).nope`) gives `undefined` in both modes; only undeclared *variables* throw.

### How to turn it on
1. **Global:** first statement of a script; applies to the whole file.
2. **Function-level:** first statement inside a function; applies only to that function.

```js
"use strict";
// x = 3.14; // Error: x is not defined

x = 3.14; // No error (non-strict)
function myFunction() {
    "use strict";
    // y = 3.14; // Error: y is not defined
}
myFunction();
```

> Correction: comments are not statements, so the `"use strict"` above is still the first statement and makes the whole file strict. `x = 3.14` then throws `ReferenceError: x is not defined` and the file stops. Only a directive placed after real code is ignored.

> Added: ES modules (`import`/`export`, `<script type="module">`) and `class` bodies are always strict; no directive needed.

## 2. The `this` keyword

> Correction: the source says "strict mode is assumed", but the file has no `"use strict"`. Run with `node`, it is a non-strict CommonJS module, so the outputs below differ from the comments. Each case is marked.

### Global scope
- In global scope, `this` is the global object, which depends on the runtime: browser `window`, Node `global`, others their own (`globalThis` works everywhere, ES2020).

```js
var a = 10;
console.log(this); // window (browser) | global (Node)
```

> Correction: in a Node CommonJS file, top-level `this` is `module.exports` (prints `{}`), not `global`. In an ES module it is `undefined`. Only in a browser classic script is it `window`.

### Function scope
- `this` depends on how the function is called.
- Non-strict: if `this` is `undefined`/`null`, it defaults to the global object. Strict: it stays `undefined`.

```js
function x() {
    console.log(this);
}

x();        // undefined (strict mode)
window.x(); // window (called with reference)
```

> Correction: the file is not strict, so `x()` prints the global object in Node. `window.x()` throws `ReferenceError: window is not defined` in Node and stops the rest of the file. It works only in a browser classic script, where `var`/function declarations become `window` properties.

### Object methods
- In a method called as `obj.method()`, `this` is the object. Same in strict and non-strict.

```js
const student1 = {
    name: "Ravi Kumar Sharma",
    info: function () {
        console.log("this inside object:", this);
    }
};

const student2 = {
    name: "Kartike"
};
```

### call / apply / bind
- Set `this` explicitly. Used to share (borrow) a method between objects.

```js
student1.info.call(student2); // this inside object: { name: 'Kartike' }
```

> Added: how the three differ.

| Method | Args | Runs now? |
|---|---|---|
| `fn.call(obj, a, b)` | listed | yes |
| `fn.apply(obj, [a, b])` | array | yes |
| `fn.bind(obj, a)` | listed, can be partial | no, returns new function |

```js
function sum(a, b) { return this.base + a + b; }
const o = { base: 10 };
console.log(sum.call(o, 1, 2), sum.apply(o, [1, 2]), sum.bind(o, 1)(2)); // 13 13 13
```

- Gotcha: a bound function cannot be re-bound; `f.bind({a: 1}).call({a: 2})` still uses `{a: 1}`. Only `new` overrides `bind`.

### Arrow functions
- Arrows have no own `this`. They take it from the enclosing (lexical) scope at definition time. An object literal `{}` is not a scope.

```js
const obj = {
    full_name: "Ravi Kumar",
    obj2: {
        info: () => {
            console.log("Arrow function this:", this);
            // inherited from global scope
        }
    },
    info2: () => {
        console.log("Arrow function this 2:", this);
        // inherited from global scope
    },
    info: function () {
        console.log("Normal function this:", this);
        // refers to obj
    },
    value: this // refers to global object (module.exports {} in Node)
};
console.log(obj.info2());
// Arrow function this 2: {}   (Node; window in browser)
// undefined                   (info2 returns nothing)
```

### Arrow inside a normal function
- The arrow takes `this` from the enclosing normal function.

```js
const newObj = {
    full_name: "Ravi Kumar",
    x: function () {
        console.log("this inside function x:", this);

        const y = () => {
            console.log("this inside arrow y:", this);
            // inherits this from x -> newObj
        };

        y();
    }
};

newObj.x();
// this inside function x: { full_name: 'Ravi Kumar', x: [Function: x] }
// this inside arrow y: { full_name: 'Ravi Kumar', x: [Function: x] }
```

> Added: classic use. In `setTimeout(function () { this })` inside a method, `this` is lost (global in browser, a `Timeout` object in Node); `setTimeout(() => this.n)` keeps the method's `this`.

### `this` in the DOM
- In an event handler (`el.addEventListener("click", function () {})`), `this` is the element the handler is attached to (`event.currentTarget`).
- Added: with an arrow handler, `this` is the outer `this`, not the element.

### `this` in classes
- Inside class methods and the constructor, `this` is the instance.
- Class bodies are strict, so an extracted method loses `this`:

```js
class A { m() { return this; } }
const m = new A().m;
console.log(m()); // undefined
```

### Arrow function case (global object)

```js
// Global scope
this.hobbies = ["chess", "cricket"];

const person = {
    name: "Ravi",
    age: 25,
    getInfo: () => {
        // Arrow has no own this; outer (lexical) scope is global scope
        console.log("My name is", this.name); // undefined
        console.log("This is this keyword", this);
        // { hobbies: ['chess', 'cricket'] }
    }
};

person.getInfo();
console.log("Again this is", this); // { hobbies: ['chess', 'cricket'] }
```

- The outputs are Node (`this` = `module.exports`). In a browser, `this` is `window`, and `this.name` is `window.name`, which is `""` by default, not `undefined`.

### Key points about `this`
1. `this` is a keyword, not a variable; it cannot be reassigned (`this = 1` is a `SyntaxError`).
2. `this` always refers to an object.
3. Its value depends on where and how it is used.
4. Arrow functions: `this` comes from the lexical scope, not the calling object.
5. Normal functions: `this` is the object calling the function.
6. Strict mode: `this` is `undefined` in standalone functions.

> Correction (2): in strict mode `this` can be `undefined` or a primitive (`f.call(5)` gives `5`); only non-strict mode boxes it to an object.

> Correction (5): only for `obj.fn()` calls. `new`, `call`/`apply`/`bind` and plain calls follow other rules (see section 3).

### Normal function example

```js
const person2 = {
    name: "sumit",
    age: 25,
    getThis: function () {
        console.log("This", this); // refers to person2
    }
};

// Global assignment
this.name = "Amit";
console.log(this);
// Node: { hobbies: [ 'chess', 'cricket' ], name: 'Amit' } | browser: window

console.log(person2.getThis());
// This { name: 'sumit', age: 25, getThis: [Function: getThis] }
// undefined
```

> Correction: the source output showed `{ name: "Amit" }` and no trailing `undefined`. `hobbies` was added to the same object earlier, and `console.log(person2.getThis())` also logs the method's return value, `undefined`.

## 3. `this` rules: call-time mental model

- Rule: `this` depends on how a function is called, not where it is written. Arrows are the exception (fixed at definition).

![How this is decided](this-rules.svg)

```js
"use strict";

const obj = {
    name: "Object",

    normal() {
        console.log("normal:", this?.name);
    },

    arrow: () => {
        console.log("arrow:", this?.name);
    }
};

const name = "Global";

// 1. Method call -> this = object
obj.normal();        // normal: Object

// 2. Function call -> this = undefined (strict mode)
const fn = obj.normal;
fn();                // normal: undefined

// 3. Forced this -> call/apply/bind
fn.call(obj);        // normal: Object

// 4. Arrow function -> takes this from outer scope (NOT caller)
obj.arrow();         // arrow: undefined (or Global in non-strict)

// 5. Constructor -> this = new object
function User(name) {
    this.name = name;
}

const u = new User("Ravi");
console.log("constructor:", u.name); // constructor: Ravi
```

> Correction: `arrow` never prints `Global`. `const`/`let` at top level never create a property on the global object. In Node the arrow's `this` is `module.exports` (`{}`), so `undefined`; in a browser non-strict script it is `window`, and `window.name` is `""`.

| Call | `this` |
|---|---|
| `obj.method()` | `obj` |
| `fn()` | `undefined` (strict) / global (non-strict) |
| `fn.call(obj)` | `obj` |
| `arrow()` | outer scope's `this` |
| `new Fn()` | new object |

- `this` is decided at call time.
- Added: priority when rules clash: `new` > `bind`/`call`/`apply` > method call > plain call.
- Gotcha: `const fn = obj.normal; fn()` loses `this`; same when passing `obj.normal` as a callback. Fix with `obj.normal.bind(obj)` or an arrow wrapper.

## 4. Temporal (modern date/time API)

### What it is
- A modern date/time API meant to replace the error-prone `Date`.
- Clear, immutable, timezone-safe. Fixes timezone bugs, DST problems and mutability.

> Added: status. Temporal is new and support is still rolling out (Firefox 139+, Chrome 144+). Node 24 has it only behind `--harmony-temporal`; elsewhere use the `@js-temporal/polyfill` package.

### Why it was introduced: problems with `Date`
1. Mutable (can change unexpectedly).
2. Confusing timezone handling (only local time and UTC).
3. DST bugs.
4. Poor date arithmetic.
5. Hard-to-reason formatting and parsing.

> Added: classic `Date` gotchas. Months are 0-based (`new Date(2026, 0, 31)` is Jan 31), and overflow rolls over: `setMonth(1)` on Jan 31 gives Mar 03 2026. Temporal `PlainDate.from("2026-01-31").add({ months: 1 })` gives `2026-02-28`.

### Key concepts
1. **Immutability:** every change returns a new object.
2. **Explicit time handling:** date, time, timezone and duration are separate types.
3. **Timezone safety:** built-in timezone awareness prevents DST bugs.

### Core types

| Type | Holds | Example use |
|---|---|---|
| `Temporal.Now` | gets current date/time (namespace, not a type) | now |
| `Temporal.PlainDate` | date only | birthday, holiday |
| `Temporal.PlainTime` | time only | alarm time |
| `Temporal.PlainDateTime` | date + time, no zone | local event |
| `Temporal.ZonedDateTime` | date + time + zone (most powerful) | meeting across zones |
| `Temporal.Instant` | exact point in time (UTC) | timestamp, logs |
| `Temporal.Duration` | time difference (days, hours, ...) | "5 days" |

> Added: `Temporal.PlainYearMonth` (card expiry `2026-05`) and `Temporal.PlainMonthDay` (yearly birthday `12-25`) also exist.

### Basic examples

```js
// Current date & time
const now = Temporal.Now.zonedDateTimeISO();
console.log(now.toString()); // e.g. 2026-12-26T12:36:34.998964224+05:30[Asia/Kolkata]

// Date only
const date = Temporal.PlainDate.from("2026-01-20");

// Time only
const time = Temporal.PlainTime.from("10:30");              // 10:30:00

// Date + Time (no timezone)
const dateTime = Temporal.PlainDateTime.from("2026-01-20T10:30"); // 2026-01-20T10:30:00

// Exact timestamp
const instant = Temporal.Instant.from("2026-01-20T05:00Z"); // 2026-01-20T05:00:00Z
```

### Duration and calculations

```js
// Duration
const duration = Temporal.Duration.from({ days: 5 }); // P5D (ISO 8601)

// Add duration
const futureDate = date.add(duration);
console.log(futureDate.toString()); // 2026-01-25 (date is still 2026-01-20)

// Difference between dates
const diff = date.until(futureDate);
console.log(diff.days); // 5
```

- Added: compare with `Temporal.PlainDate.compare(a, b)` (-1, 0, 1); `a.equals(b)` for equality. Do not use `<` / `===`.

### Timezone handling

```js
const zoned = Temporal.ZonedDateTime.from(
    "2026-01-20T10:30[Asia/Kolkata]"
);

console.log(zoned.timeZoneId); // Asia/Kolkata
```

- Not verified on a shipping engine: Node 24's flagged build is an older draft; it prints `undefined` for `timeZoneId` (old name `timeZone`) and shows `Asia/Calcutta`. The current spec gives `Asia/Kolkata`.

### Date vs Temporal

| Feature | Date | Temporal |
|---|---|---|
| Mutability | Mutable | Immutable |
| Timezone safety | Poor | Excellent (any IANA zone) |
| DST handling | Bug-prone | Safe |
| Readability | Confusing (0-based months) | Clear and explicit (1-based months) |
| API design | Old (1995) | Modern |

### Real-world use cases
- Scheduling, booking and reservation apps, calendar and reminder apps.
- Global apps with timezones; finance and reporting systems.

### When to use
- Timezones are involved, accuracy matters, the app is global, or you want predictable date/time logic.

### Interview one-liners
1. **What is Temporal?** A modern JavaScript API for handling dates and times safely, fixing the flaws of `Date`.
2. **Why Temporal over Date?** It is immutable, timezone-aware, and avoids DST and mutation bugs.
3. **Biggest advantage?** Clear separation of date, time, timezone and duration.
