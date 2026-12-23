# Promises

## What is a Promise
- An object that represents a value which may be available now, in the future, or never.
- Three states: **Pending**, **Fulfilled**, **Rejected**. Settled = fulfilled or rejected.
- Standard since ES2015 (ES6).

> Added: How it works: `.then`/`.catch`/`.finally` callbacks always run later as **microtasks**, even when the promise is already settled.

## Create a Promise (way 1): resolve or reject
```js
let val = 10;

const promise1 = new Promise((resolve, reject) => {
    if (val <= 10) {
        resolve("Value is less than and equal to 10");
    } else {
        reject("Value is greater than 10");
    }
    // Last line will called even the promise is going to be rejected/resolved
    console.log("Inside the promise <><<>>>");
});

promise1.then(res => {
    console.log("Promise is resolved:", res);
}).catch(err => {
    console.log("Promise is rejected with error:", err);
});
// Inside the promise <><<>>>                              (sync, printed first)
// Promise is resolved: Value is less than and equal to 10 (later, microtask)
```
- The executor runs **synchronously** inside `new Promise`. `resolve`/`reject` do not stop it; use `return resolve(...)` to stop.
- Reject with `new Error(...)` rather than a string, so you get a stack trace.

## Create a Promise (way 2): resolve later
```js
let val2 = 20; // declared but never used
const promise2 = new Promise(resolve => {
    setTimeout(() => {
        resolve("Promise is resolved after 5 seconds");
    }, 5000);
});

promise2.then(res => {
    console.log("Resolved:", res);
});
// Resolved: Promise is resolved after 5 seconds   (after 5 s)
```

## Why Promises
Promises handle asynchronous operations and avoid callback hell (deeply nested callbacks), making code cleaner and more readable.

## Promise rules
1. Every promise has a `.then()` method.
2. Pending -> Fulfilled OR Rejected.
3. Once settled, state cannot change.
4. Settled value cannot change.

> Correction: the source said "Promise must have a `.then()` method". That is the Promises/A+ definition of a **thenable** (any object with `.then`). Every real promise has `.then`, and `await`/`resolve()` adopt any thenable.

```js
new Promise((res, rej) => { res(1); res(2); rej(3); }).then(v => console.log(v)); // 1 (later calls ignored)
```

## Promise chaining
Each `.then` returns a **new** promise that resolves to the callback's return value.
```js
let pro = new Promise((resolve) => {
    setTimeout(() => resolve(1), 1000);
});

let data = pro.then(result => {
    console.log(result); // 1
    return result * 2;
}).then(result => {
    console.log(result); // 2
    return result * 3;
}).then(result => {
    console.log(result); // 6
    return result * 4;
});

console.log("Data is", data); // Data is Promise { <pending> }  (printed before 1, 2, 6)
```
- `data` is the last promise in the chain; it later resolves to `24`.
- Without `return`, the next `.then` gets `undefined`. Returning a promise makes the chain wait for it.

## Promise.all
```js
Promise.all([Promise1, Promise2, Promise3])
    .then(result => console.log(result))
    .catch(error => console.log(`Error in promises ${error}`));
// ReferenceError: Promise1 is not defined  (thrown synchronously, stops the rest of the file)
```
> Correction: `Promise1`, `Promise2`, `Promise3` are never defined. Use the promises created above:

```js
Promise.all([promise1, promise2, pro])
// [ 'Value is less than and equal to 10', 'Promise is resolved after 5 seconds', 1 ]  (after ~5 s)
```
- Order of results is the same as input order, not finish order.
- Rejects as soon as any one rejects (fail-fast); the others keep running but their results are ignored.

## Promise.race
```js
var p1 = new Promise(resolve => {
    setTimeout(resolve, 500, "one"); // extra setTimeout args are passed to the callback
});

var p2 = new Promise(resolve => {
    setTimeout(resolve, 100, "two");
});

Promise.race([p1, p2]).then(value => {
    console.log(value); // two
});
```
> Added: When to use: `race` for timeouts (`Promise.race([fetch(url), timeoutPromise])`). `Promise.race([])` stays pending forever.

## Pros and cons
| Pros | Cons |
| --- | --- |
| Avoids callback hell | Slightly complex (microtask timing, forgotten `return`) |
| Clean sequential async code | Needs polyfill only for very old browsers (IE11) |
| Concurrent waiting with `Promise.all` | Cannot be cancelled (use `AbortController` for `fetch`) |
| Better error handling (one `.catch`) | Unhandled rejections crash Node (v15+) |

> Correction: `Promise.all` does not "run" anything in parallel. The async work starts when each promise is created; `all` only waits for them together.

## Promise notes
- `async` functions always return a promise.
- Use `.then`, `.catch`, `.finally`.
- Chaining needs `return` in each `.then` to pass a value on.
- Only one `.catch` at the end is needed: a rejection skips every `.then` until the next `.catch`.
- `resolve`/`reject` take effect only once.
- Settled = resolved (fulfilled) or rejected.

> Added: `.finally(cb)` gets no argument and passes the original value or error through. `.then` after `.catch` also runs, but receives the `.catch` return value.

## Producer and consumer
The producer creates the promise; the consumer attaches `.then`/`.catch`.
```js
const availableProducts = ["shoes", "pant", "shirt"];

const checkAvailability = (item) => {
    return new Promise((resolve, reject) => {
        if (availableProducts.includes(item)) {
            resolve(`${item} is available`);
        } else {
            reject(new Error(`${item} does not available`));
        }
    });
};

checkAvailability("shirt").then(res => {
    console.log("Response is", res);
}).then(() => {
    console.log("Payment is made");
}).catch(err => {
    console.log("Error is", err);
}).then(() => {
    console.log("No matter what happened, I'll be called");
});

checkAvailability("jeans").then(res => {
    console.log("Response is", res);
}).catch(err => {
    console.log("Error is", err.message);
});
// Response is shirt is available
// Payment is made
// Error is jeans does not available
// No matter what happened, I'll be called
```
- Gotcha: the two chains interleave. Each `.then` step is one microtask, so "Error is jeans..." prints before the shirt chain's last step.

## Promise APIs
| Method | Resolves when | Rejects when | Result | Added in |
| --- | --- | --- | --- | --- |
| `Promise.all` | All fulfil | Any rejects (fail-fast) | Array of values, input order | ES2015 |
| `Promise.allSettled` | All settle | Never | Array of `{status, value}` / `{status, reason}` | ES2020 |
| `Promise.race` | First to settle fulfils | First to settle rejects | Value or error of first settled | ES2015 |
| `Promise.any` | First fulfils | All reject | First value, or `AggregateError` (`err.errors`) | ES2021 |

> Correction: `race` rejects only if the **first settled** promise rejects, not whenever any one rejects.

> Added: `Promise.resolve(v)` / `Promise.reject(e)` create already-settled promises.

## Async / await
`async`/`await` (ES2017) is syntax over promises: `await` pauses the function, not the thread.
```js
async function testFunction() {
    console.log("Inside test function");
    const res = await fetch("http://localhost:3000/books");
    console.log("Before Response");
    const user = await res.json();
    console.log("User resolved");
    return user;
}

console.log("Before calling testFunction");
let a = testFunction();
console.log("After calling testFunction");
console.log(a);
a.then(data => console.log("Data is", data));
console.log("Last line of the code");
// Before calling testFunction
// Inside test function        (runs sync until the first await)
// After calling testFunction
// Promise { <pending> }
// Last line of the code
// Before Response             (after fetch resolves)
// User resolved
// Data is [ ...books ]
```
> Correction: with no server on `localhost:3000`, `fetch` rejects with `TypeError: fetch failed`. Nothing catches it, so Node exits with an unhandled rejection after "Last line of the code". Add `try/catch` or `a.catch(...)`. Output after "Last line" was verified with a stubbed `fetch`.

Key points:
- `async` returns a promise (a returned value is wrapped; a thrown error becomes a rejection).
- `await` waits for a promise (or any thenable).
- `await` only inside `async` functions (or at the top level of ES modules).
- Use `try/catch` for error handling.
- Multiple `await` allowed; each one runs after the previous finishes.
- Use `Promise.all` for parallel execution.

> Added: error handling and sequential vs parallel:

```js
async function loadBooks() {
    try {
        const [a, b] = await Promise.all([fetch(url1), fetch(url2)]); // concurrent: time = slowest
        // await fetch(url1); await fetch(url2);                      // sequential: time = sum
    } catch (err) {
        console.log("Failed:", err.message);
    }
}
```

## Execution order (gotcha)
> Added: sync code -> all microtasks (promise callbacks, `await` continuations) -> one macrotask (`setTimeout`) -> microtasks again ...

```js
console.log("sync");
setTimeout(() => console.log("timeout"), 0);
Promise.resolve().then(() => console.log("micro"));
// sync
// micro
// timeout
```
Full run of this file (after fixing `Promise.all`, with `fetch` stubbed): `Inside the promise`, `Data is Promise { <pending> }`, the async/await sync lines, then microtasks (`Promise is resolved: ...`, shirt/jeans chain, `Before Response`, `User resolved`, `Data is ...`), then timers: `two` (100 ms), `1 2 6` (1 s), `Resolved: ...` (5 s), and the `Promise.all` array.
