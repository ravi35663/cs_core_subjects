# JavaScript Part 8: Arrays, Spread/Rest, Async Basics and Browser Storage

1. [slice vs splice](#1-slice-vs-splice)
2. [Default parameters, spread and rest](#2-default-parameters-spread-and-rest)
3. [Blocking vs non-blocking](#3-blocking-vs-non-blocking)
4. [Modules, scope, cookies, Web Storage and workers](#4-modules-scope-cookies-web-storage-and-workers)
5. [localStorage in practice](#5-localstorage-in-practice)

## 1. slice vs splice

### `Array.prototype.slice(start, end?)`
- Returns a new array of selected elements. `end` is excluded; omit it to go to the end.
- Does not modify the original array (non-mutating).

```js
var arrayIntegers = [1, 2, 3, 4, 5];

var arrayIntegers1 = arrayIntegers.slice(0, 2); // [1, 2]
var arrayIntegers2 = arrayIntegers.slice(2, 3); // [3]
var arrayIntegers3 = arrayIntegers.slice(4);    // [5]
// arrayIntegers is still [1, 2, 3, 4, 5]
```

> Added: negative indexes count from the end: `slice(-2)` -> `[4, 5]`, `slice(1, -1)` -> `[2, 3, 4]`. `slice()` makes a shallow copy. `start >= end` gives `[]`.

### `Array.prototype.splice(start, deleteCount?, ...items)`
- Adds or removes elements in place. Returns the removed elements as an array.
- Omit `deleteCount` to remove everything from `start` to the end.

```js
var arrayIntegersOriginal1 = [1, 2, 3, 4, 5];
var arrayIntegersOriginal2 = [1, 2, 3, 4, 5];
var arrayIntegersOriginal3 = [1, 2, 3, 4, 5];

var arrayIntegers1 = arrayIntegersOriginal1.splice(0, 2);
// returns [1, 2]; original becomes [3, 4, 5]

var arrayIntegers2 = arrayIntegersOriginal2.splice(3);
// returns [4, 5]; original becomes [1, 2, 3]

var arrayIntegers3 = arrayIntegersOriginal3.splice(3, 1, "a", "b", "c");
// removes 1 element at index 3, inserts "a", "b", "c"
// returns [4]; original becomes [1, 2, 3, "a", "b", "c", 5]
```

> Correction: the source re-declares `arrayIntegers1/2/3` with `var`, so the splice results silently overwrite the earlier slice results (`var` allows redeclaration; `let`/`const` would throw a SyntaxError). Use different names.

> Added: insert without removing with `deleteCount = 0`: `[1, 2, 3].splice(1, 0, "x")` returns `[]`, array becomes `[1, "x", 2, 3]`. ES2023 `toSpliced()` is the non-mutating version.

### Comparison

| | `slice()` | `splice()` |
|---|---|---|
| Mutates original | No | Yes |
| Returns | Selected subset | Removed elements |
| Used to | Extract / copy | Insert, remove, replace |
| Complexity | O(k), k = copied items | O(n), shifts later elements |

## 2. Default parameters, spread and rest

### Default parameters
Used when no argument or `undefined` is passed.

```js
function greetings(gr = "hi") {
    console.log(gr);
}
greetings();        // hi
greetings("hello"); // hello
```

> Added: gotcha: `null` does not trigger the default: `greetings(null)` logs `null`.

### Spread operator (`...`)
Expands an iterable (array, string, Set, Map) into single elements.

```js
let a = [1, 2, 3, 4];
let b = [10, 20, 30];

function test() {
    console.log(a, b); // [1, 2, 3, 4] [10, 20, 30]
}
test();

let arr = [10, 20, 30];
console.log(arr);    // [10, 20, 30]
console.log(...arr); // 10 20 30
```

### String to array with spread
Spread breaks a string into single characters.

```js
let name = "Ravi";
let lastName = "Kumar";
let arrFullName = [...name, ...lastName];
// ['R','a','v','i','K','u','m','a','r']
```

> Correction: spread makes a new array but only a shallow copy. Primitives are copied by value; nested objects/arrays are still shared references. Use `structuredClone()` for a deep copy.

### Spread with objects
Used to clone and merge objects. If properties clash, the last one wins.

```js
const obj = {
    name: "Sumit",
    age: 25,
    email: "sumit@getnada.com"
};

const obj2 = { ...obj }; // clone object (shallow)

const newObj = { roll_no: 123, ...obj2 };
// { roll_no: 123, name: 'Sumit', age: 25, email: 'sumit@getnada.com' }
// { a: 1, ...{ a: 2 } } -> { a: 2 };  { ...{ a: 2 }, a: 1 } -> { a: 1 }
```

> Correction: objects are not iterable. Object spread (ES2018) works only inside `{}`; `[...obj]` throws `TypeError: obj is not iterable`. Object spread copies only own enumerable properties.

### Spread vs rest
Same `...` syntax. Spread expands; rest collects remaining elements into a real array.

```js
function doSum(...items) { // rest operator
    let sum = 0;
    for (let item of items) {
        sum += item;
    }
    console.log(sum);
}

doSum(1);                // 1
doSum(1, 2, 3, 4, 5, 6); // 21
```

- Rest parameter must be the last parameter (and only one is allowed); otherwise SyntaxError.

| | Spread | Rest |
|---|---|---|
| Where | Call args, array/object literals | Function params, destructuring |
| Does | Expands values | Collects values into an array/object |
| Example | `fn(...arr)` | `function fn(...args)`, `const [x, ...others] = arr` |

> Added: rest vs `arguments`: rest is a real array (has `map`, `reduce`) and works in arrow functions; `arguments` is array-like and does not exist in arrows.

## 3. Blocking vs non-blocking

### Blocking
Blocking code stops the program until the task completes. The main thread is busy, so nothing else runs (no clicks, renders or timers).

```js
console.log("Start (Blocking)");

function blockingTask() {
    const start = Date.now();
    // Busy-wait loop to block the thread for ~2 seconds
    while (Date.now() - start < 2000) {}
    console.log("Blocking task completed");
}

blockingTask();
console.log("End (Blocking)");
// Start (Blocking)
// Blocking task completed
// End (Blocking)
```

### Non-blocking
The program continues without waiting. Long work is handed off and its callback runs later.

```js
console.log("Start (Non-Blocking)");

function nonBlockingTask() {
    setTimeout(() => {
        console.log("Non-blocking task completed");
    }, 2000);
}

nonBlockingTask();
console.log("End (Non-Blocking)");
// Start (Non-Blocking)
// End (Non-Blocking)
// Non-blocking task completed
```

> Added: when both run in one file (as in the source), the full output is the 3 blocking lines, then `Start/End (Non-Blocking)`, then after 2 s `Non-blocking task completed`.

![Event loop: setTimeout hands off to Web APIs, callback queued, event loop runs it when stack is empty](event-loop.svg)

- How it works: JS is single-threaded. `setTimeout` hands the timer to the browser/libuv. When it expires, the callback goes to the task queue; the event loop runs it only when the call stack is empty.
- Gotcha: `setTimeout(fn, 0)` still runs after all sync code and after promise callbacks (microtasks run before the next macrotask).
- Gotcha: the delay is a minimum, not a guarantee. A busy stack delays it further.
- When to use: blocking only for short CPU work; use async APIs for I/O, and Web Workers / `worker_threads` for heavy CPU work.

## 4. Modules, scope, cookies, Web Storage and workers

### Modules
Small, independent, reusable units of code. Foundation of many design patterns; usually export an object, function or constructor.
- Why: maintainability, reusability, namespacing.

> Added: two systems: ES modules (`import`/`export`, static, async loading, strict mode by default) and CommonJS (`require`/`module.exports`, sync, Node). In the browser use `<script type="module">`.

### Scope
Scope defines where variables, functions and objects are accessible.

> Correction: JS scope is lexical: it is fixed by where code is written, not decided at runtime. Kinds: global, function, block (`let`/`const`), module.

### IndexedDB
Low-level, client-side storage API for large amounts of structured data, including files/blobs. Supports indexes for fast searches.
- Asynchronous, transactional, available in workers (unlike Web Storage).

### postMessage
Enables cross-origin communication between `Window` objects (page and iframe, or popup). Normally scripts can talk only under the same-origin policy (same protocol, host and port).

> Correction: it is safe only when used correctly: pass an explicit `targetOrigin` (not `"*"`) when sending, and check `event.origin` when receiving.

```js
iframe.contentWindow.postMessage("hi", "https://child.example.com");
window.addEventListener("message", (e) => {
    if (e.origin !== "https://parent.example.com") return;
    console.log(e.data);
});
```

### Cookies
Store small key/value strings in the browser. Used to remember user info: stored on a visit, reused on the next visit.

```js
document.cookie = "username=John";
document.cookie = "userage=25";
document.cookie; // 'username=John; userage=25'
```

> Correction: the property is `document.cookie`, not `document.cookies`. Each assignment adds or updates one cookie; it does not overwrite the others.

#### Cookie options
- **Expiry:** without `expires`/`max-age`, it is a session cookie, deleted when the browser closes (session restore may keep it).
- **Path:** limits the cookie to a path.

```js
document.cookie = "username=John; expires=Thu, 08 Jun 2023 12:00:00 UTC";
document.cookie = "username=John; path=/services";
```

> Correction: 8 Jun 2023 was a Thursday, not Saturday. Prefer `max-age=<seconds>`.

> Added: security flags: `Secure` (HTTPS only), `HttpOnly` (hidden from JS, server-set only, protects against XSS theft), `SameSite=Strict|Lax|None` (CSRF protection), `Domain`.

#### Delete a cookie
Set an expiry date in the past. The path (and domain) must match the original cookie.

```js
document.cookie = "username=; expires=Fri, 07 Jun 2019 00:00:00 UTC; path=/;";
```

### Web Storage
Stores key/value strings locally, more efficiently than cookies. Access via `window.localStorage` and `window.sessionStorage`.
- **localStorage:** no expiry.
- **sessionStorage:** one session; cleared when the tab is closed.

```js
localStorage.setItem("logo", document.getElementById("logo").value);
localStorage.getItem("logo");

sessionStorage.setItem("key", "value");
let data = sessionStorage.getItem("key");
sessionStorage.removeItem("key");
sessionStorage.clear();
```

Feature check:

```js
if (typeof Storage !== "undefined") {
    // Web Storage supported
} else {
    // No Web Storage support
}
```

### Cookie vs localStorage vs sessionStorage

| | Cookies | localStorage | sessionStorage |
|---|---|---|---|
| Accessible by | Server and client (sent with every request) | Client only | Client only |
| Lifetime | Configurable expiry | Until deleted | Until tab closes |
| Size | ~4KB per cookie | ~5MB per origin | ~5MB per origin |
| HTTPS-only option | Yes (`Secure` flag) | No flag (scoped by origin) | No flag (scoped by origin) |
| Hidden from JS | Possible (`HttpOnly`) | No | No |

- Major difference: localStorage persists after the browser closes; sessionStorage does not.

> Correction: "SSL supported / No SSL" means cookies have a `Secure` flag; Web Storage has none, but `https://` and `http://` are different origins, so their storage is already separate.

### Why Web Storage
Larger size, data never sent to the server (no request overhead).

> Correction: it is not "more secure" than cookies: any script on the page (including XSS) can read it, and it cannot be `HttpOnly`. Keep auth tokens in `HttpOnly` cookies. It is also synchronous, so large reads/writes block the main thread.

### StorageEvent
Fires on `window` when storage is changed by another document (another tab/window of the same origin), not in the tab that made the change.

```js
window.onstorage = function (e) {
    console.log(
        "The " + e.key + " key has been changed from " + e.oldValue + " to " + e.newValue + "."
    );
};
```

### Service Worker
A background JS file that runs separately from web pages. Enables offline support, background sync, push notifications, request interception and cache management.
- Cannot access the DOM. Talks to controlled pages via `postMessage`; the pages update the DOM.
- Terminated when idle, so global variables are lost. Persist data in IndexedDB (or the Cache API).

> Added: requires HTTPS (or localhost). Lifecycle: register -> install -> activate -> fetch events.

### Web Workers
Run scripts on a background thread so heavy work does not block the UI.

```js
if (typeof Worker !== "undefined") {
    // Web Worker supported
} else {
    // No Web Worker support
}
```

`counter.js`:

```js
let i = 0;
function timedCount() {
    i = i + 1;
    postMessage(i);
    setTimeout("timedCount()", 500);
}
timedCount();
```

> Correction: passing a string to `setTimeout` is eval-like and blocked by strict CSP. Use `setTimeout(timedCount, 500);`.

`web_worker_example.js`:

```js
if (typeof w == "undefined") {
    w = new Worker("counter.js");
}

w.onmessage = function (event) {
    document.getElementById("message").innerHTML = event.data;
};

w.terminate(); // terminate worker
w = undefined; // allow reuse (the check above creates a new worker)
```

> Correction: `w` is never declared, so it becomes an implicit global and throws `ReferenceError` in strict mode/modules. Declare `let w;` first.

- Workers have no access to `window`, `document` or `parent` (no DOM). They do have `self`, `fetch`, timers, `navigator`, `location` (read-only), IndexedDB.
- Data passed with `postMessage` is copied (structured clone), not shared.

| | Web Worker | Service Worker |
|---|---|---|
| Purpose | Heavy CPU work off the main thread | Network proxy, offline, push |
| Lifetime | Tied to the page | Independent of pages, event-driven |
| Created by | `new Worker(url)` | `navigator.serviceWorker.register(url)` |

## 5. localStorage in practice

Browser-only code (`window` is undefined in Node: `ReferenceError: window is not defined`). Output below verified with Node's experimental `localStorage`.

### Set and get

- `setItem(key, value)` stores data; values are always stored as strings.
- `getItem(key)` returns the value, or `null` if the key is missing.

```js
let user_name = "Ravi";
window.localStorage.setItem("name", user_name);

var value = localStorage.getItem("name");
console.log("Value is", value); // Value is Ravi
```

> Added: gotcha: `setItem("n", 5)` then `getItem("n")` returns `"5"` (string). Objects without `JSON.stringify` become `"[object Object]"`.

### Store an object
Convert to a string with `JSON.stringify()`, back with `JSON.parse()`.

```js
var person = { name: "ravi", email: "ravi@getnada.com" };
localStorage.setItem("person", JSON.stringify(person));

var str_person = localStorage.getItem("person");
var obj_person = JSON.parse(str_person);

console.log("str_person", str_person);     // str_person {"name":"ravi","email":"ravi@getnada.com"}
console.log("Original person", obj_person); // Original person { name: 'ravi', email: 'ravi@getnada.com' }
```

### Remove, length, clear

```js
localStorage.removeItem("name"); // removes one key
console.log(localStorage.length); // 1 (only "person" left, if storage was empty before)
localStorage.clear();             // removes all keys
```

> Added: iterate with `localStorage.key(i)` for `i < length`.

### Key facts
1. localStorage and sessionStorage store only strings, and their APIs work the same way.
2. Capacity is about 5MB each, per origin (browser/device dependent).
3. Storage is shared by the same origin (protocol + host + port).
4. sessionStorage data is cleared when the tab is closed; localStorage data never expires unless removed.
5. Neither is sent with network requests (unlike cookies).

> Correction: a session is per tab: it survives reloads and restores, ends when the tab closes (not "when the user leaves"), and each tab has its own sessionStorage even for the same URL.

> Correction: `localStorage` is a `Storage` object (key/value store with methods), not a plain object returning a "key-value pair".
