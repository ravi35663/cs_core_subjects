# JavaScript Events

> Source files: `index.js`, `event.js`, `event.html`, `event-loop.js`. The DOM examples need a browser; the event-loop examples run with `node`.

## Contents

1. [Events and Event Listeners](#1-events-and-event-listeners)
2. [Event Flow, DOM, and Browser Basics](#2-event-flow-dom-and-browser-basics)
3. [Event Loop](#3-event-loop)

---

## 1. Events and Event Listeners

Source files: `event.js` (concepts and listener example) and `event.html` (the demo page that loads it).

### What Are Events

- Events are actions or occurrences in the browser.
- Examples: clicking a button, moving the mouse, pressing a key.
- JavaScript listens to these events and responds to them.
- Used to build interactive and dynamic web applications.
- Events can occur on elements like buttons, inputs, or the document.

**How it works:** The browser detects the action, creates an `Event` object, and dispatches it through the DOM (capture, target, bubble). Your handler runs later as a task from the event loop, never in the middle of other running code.

### Types of Events

| # | Type | Triggered when | Examples |
|---|---|---|---|
| 1 | Click event | An element is clicked (button, link, etc.) | `click`, `dblclick` |
| 2 | Mouse events | Mouse actions happen | `mousemove`, `mousedown`, `mouseleave` |
| 3 | Keyboard events | Keyboard actions happen | `keydown`, `keyup`, `keypress` |
| 4 | Form events | Form elements change or are sent | `submit`, `change`, `input` |
| 5 | Focus events | An element gains or loses focus | `focus`, `blur` |
| 6 | Window events | The browser window changes | `load`, `resize`, `unload` |
| 7 | Custom events | User-defined, for specific application needs | `new CustomEvent("cart:add")` |

> Correction: `keypress` is deprecated. Use `keydown` (fires for every key, including arrows and Escape) and read `event.key`.

> Correction: `unload` is deprecated and unreliable (it breaks the back/forward cache and often does not fire on mobile). Use `pagehide` or `visibilitychange` instead.

#### `input` vs. `change`

- `input`: fires on every keystroke while the value changes.
- `change`: fires once, when the user commits the value (for a text box, on blur).

#### Mouse event gotcha

`mouseenter` / `mouseleave` do not bubble and ignore child elements. `mouseover` / `mouseout` bubble and fire again when moving over children.

#### Custom Events

> Correction: The original listed custom events without an example. Create one with `CustomEvent`, pass data in `detail`, and fire it with `dispatchEvent`.

```javascript
const button = document.getElementById("btn");

button.addEventListener("cart:add", (event) => {
    console.log("Added item:", event.detail.id);
});

button.dispatchEvent(new CustomEvent("cart:add", {
    detail: { id: 42 },
    bubbles: true, // custom events do not bubble unless you set this
}));
// Added item: 42
```

**Gotcha:** `dispatchEvent` runs the listeners synchronously, right away. Real user events are queued as tasks.

### Event Listener

- Used to listen and respond to events on elements.
- `addEventListener` attaches an event handler to an element.

```javascript
const button = document.getElementById("btn");

button.addEventListener("click", (event) => {
    console.log("Button is clicked", event);
});
// On click: Button is clicked PointerEvent {...}
```

> Note: In current browsers a mouse click gives a `PointerEvent` (it extends `MouseEvent`).

#### Syntax and options

```javascript
element.addEventListener(type, handler, options);
// options: true / false (capture) or an object:
// { capture: false, once: true, passive: true, signal: controller.signal }
```

- `once: true`: the listener removes itself after the first call.
- `passive: true`: promises not to call `preventDefault()`, so scrolling stays smooth.
- `signal`: remove the listener by calling `controller.abort()`.

#### Removing a listener

You must pass the **same function reference**. An inline arrow function cannot be removed.

```javascript
function handleClick() {
    console.log("clicked");
}

button.addEventListener("click", handleClick);
button.removeEventListener("click", handleClick); // works

button.addEventListener("click", () => {});
button.removeEventListener("click", () => {});    // does nothing (different function)
```

#### `addEventListener` vs. `onclick`

| `addEventListener` | `element.onclick = fn` |
|---|---|
| Many handlers for the same event | Only one; a new assignment replaces the old one |
| Supports capture, `once`, `passive` | Bubbling only, no options |
| Preferred in modern code | Fine for quick demos |

### Demo Page (`event.html`)

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>Learning About Event</title>
</head>
<body>

    <!-- Button element used to trigger click events -->
    <button id="btn">Click me</button>

    <script src="./event.js"></script>

</body>
</html>
```

Open the page in a browser, open DevTools, and click the button to see the log.

### Why the `<script>` Tag Is at the Bottom of `<body>`

- The browser loads HTML and builds the DOM from top to bottom.
- If JavaScript runs before the DOM is ready, elements may not exist yet (`getElementById("btn")` returns `null`, and `addEventListener` throws a `TypeError`).
- Placing the script at the bottom ensures the DOM and CSSOM are loaded.
- This avoids errors and improves page load performance (the page content is parsed and shown before the script is downloaded and run).

> Correction: More precisely, only the elements **above** the script tag exist when it runs. A classic script blocks HTML parsing while it downloads and runs, so at the bottom it blocks nothing visible.

**Modern alternative:** put the script in `<head>` with `defer`. It downloads in parallel and runs after the HTML is parsed, just before `DOMContentLoaded`.

| Attribute | Blocks parsing? | Runs when | Keeps order? |
|---|---|---|---|
| none | Yes | Immediately when reached | Yes |
| `defer` | No | After HTML is parsed | Yes |
| `async` | No (only while running) | As soon as it downloads | No |

```html
<head>
    <script src="./event.js" defer></script>
</head>
```

---

## 2. Event Flow, DOM, and Browser Basics

### Event Flow

- Event flow is the order in which an event is received on a web page.
- When an element is nested, the event travels through its parents.
- Phases of event flow:
    1. **Capturing** (top to bottom): from `window` down to the target's parent.
    2. **Target**: listeners on the target element itself run.
    3. **Bubbling** (bottom to top): from the target's parent back up to `window`.

> Correction: The original said there are two phases. The DOM spec defines three: capturing, target, and bubbling. You can read the current one with `event.eventPhase` (1, 2, or 3).

![Event flow: capturing, target, bubbling](./event-flow.svg)

### Event Bubbling

- The event starts from the target element.
- Then it moves upward to the parent elements.
- It continues until it reaches the outermost element (`document`, then `window`).
- This is the default: `addEventListener(type, fn)` listens in the bubbling phase.

```javascript
document.getElementById("parent").addEventListener("click", () => {
    console.log("Parent clicked (Bubbling)");
});

document.getElementById("child").addEventListener("click", () => {
    console.log("Child clicked (Bubbling)");
});
```

```html
<div id="parent">
    <button id="child">Click Me</button>
</div>
```

Output when the button is clicked:

```text
Child clicked (Bubbling)
Parent clicked (Bubbling)
```

**Gotcha:** Not every event bubbles. `focus`, `blur`, `mouseenter`, `mouseleave`, and `load` do not. Use `focusin` / `focusout` if you need a bubbling focus event. Check with `event.bubbles`.

### Event Capturing

- The event starts from the outermost element.
- Then it moves downward to the target element.
- Turn it on by passing `true` (or `{ capture: true }`) as the third argument.

```javascript
document.getElementById("parent").addEventListener(
    "click",
    () => {
        console.log("Parent clicked (Capturing)");
    },
    true // enable capturing phase
);

document.getElementById("child").addEventListener(
    "click",
    () => {
        console.log("Child clicked (Capturing)");
    },
    true
);
```

Output when the button is clicked (same HTML as above):

```text
Parent clicked (Capturing)
Child clicked (Capturing)
```

**When to use:** Capturing is rare. Use it when a parent must see (or block) an event before any child handler runs.

### Stop Propagation

`event.stopPropagation()` stops the event from moving to the next element in the path.

```javascript
document.getElementById("parent").addEventListener("click", () => {
    console.log("Parent clicked");
});

document.getElementById("child").addEventListener("click", (event) => {
    event.stopPropagation();
    console.log("Child clicked only");
});
```

Output when the button is clicked:

```text
Child clicked only
(Parent click will not execute)
```

> Correction: Each output above is true only if that example runs alone. `index.js` registers all three examples on the same elements, so one click prints:
>
> ```text
> Parent clicked (Capturing)
> Child clicked (Capturing)
> Child clicked (Bubbling)
> Child clicked only
> ```
>
> The parent capturing listener runs first (capture phase). On the target, capturing listeners run first, then the others in the order they were added. Then `stopPropagation()` stops bubbling, so neither "Parent clicked (Bubbling)" nor "Parent clicked" print.

| Method | What it does |
|---|---|
| `stopPropagation()` | Stops the event moving to other elements. Other listeners on the **same** element still run. |
| `stopImmediatePropagation()` | Same, and also skips the remaining listeners on the same element. |
| `preventDefault()` | Stops the browser's default action (link navigation, form submit). Does **not** stop propagation. |

### Submit a Form Using JavaScript

Forms can be submitted programmatically.

```javascript
function submitForm() {
    document.forms[0].submit();
}
```

**Gotcha:** `form.submit()` skips HTML validation and does **not** fire the `submit` event, so your `submit` listeners do not run. Use `form.requestSubmit()` to behave like a real click on the submit button.

### `load` vs. `DOMContentLoaded`

| Event | Fires when | Waits for images, CSS, iframes? |
|---|---|---|
| `DOMContentLoaded` (on `document`) | HTML is fully loaded and parsed, and the DOM is built | No |
| `load` (on `window`) | The whole page, including all assets, is fully loaded | Yes |

```javascript
document.addEventListener("DOMContentLoaded", () => console.log("DOM ready"));
window.addEventListener("load", () => console.log("Everything loaded"));
// DOM ready
// Everything loaded
```

> Correction: "Does NOT wait for CSS" is only partly true. `DOMContentLoaded` does wait for normal and `defer` scripts to run, and a script placed after a stylesheet waits for that stylesheet. So CSS can delay it indirectly. It does not wait for images or `async` scripts.

### Native, Host, and User Objects

#### Native Objects

- Built-in objects defined by the ECMAScript specification.
- Exist in every JavaScript environment.
- Examples: `Object`, `Array`, `String`, `Math`, `RegExp`, `Function`.

#### Host Objects

- Provided by the browser or runtime (Node.js), not by the language.
- Examples:
    - `window`, `document`, `console`
    - `XMLHttpRequest`
    - `fetch`, `navigator.geolocation`
    - `setTimeout`, `setInterval`
    - Node.js modules (`fs`, `http`)
    - `process` object

**Gotcha:** Host objects differ by environment. `window` and `document` do not exist in Node.js; `process` and `fs` do not exist in the browser.

#### User Objects

- Objects created by developers in JavaScript.
- Example: user profile objects.

```javascript
const userProfile = { name: "Ravi", role: "SDE" }; // a user object
```

### Debugging JavaScript

Common tools and techniques:

1. **Chrome DevTools:** breakpoints, step through code, watch variables, network tab.
2. **`debugger` statement:** pauses execution at that line when DevTools is open (no effect otherwise).
3. **`console.log()`:** print values. Also useful: `console.table()`, `console.error()`, `console.trace()`.

```javascript
function total(items) {
    debugger; // execution pauses here if DevTools is open
    return items.reduce((sum, x) => sum + x, 0);
}
```

### Attribute vs. Property

- **Attributes** are defined in HTML. They are the initial values, always strings.
- **Properties** are defined on the DOM object. They hold the current, live value and can be any type.

```html
<input type="text" value="Name">
```

```javascript
const input = document.querySelector("input");
input.getAttribute("value"); // "Name"  (HTML attribute)
input.value;                 // "Name"  (DOM property)

// After the user types "Ravi" in the box:
input.getAttribute("value"); // "Name"  (attribute keeps the initial value)
input.value;                 // "Ravi"  (property shows the current value)
```

### Same-Origin Policy

- Restricts JavaScript from reading data from a different origin.
- **Origin = protocol + hostname + port.**
- Protects sensitive data from malicious scripts.

| URL compared with `https://example.com` | Same origin? |
|---|---|
| `https://example.com/page` | Yes (only path differs) |
| `http://example.com` | No (protocol) |
| `https://api.example.com` | No (hostname) |
| `https://example.com:8080` | No (port) |

**How to allow cross-origin requests:** the server sends CORS headers such as `Access-Control-Allow-Origin`. The browser enforces the policy, not the server.

### URI (Uniform Resource Identifier)

- A general identifier for resources.
- Can be a URL or a URN.
- Does not always specify the location.
- Used to identify resources like pages, images, and services.
- Example of a URN (name only, no location): `urn:isbn:0451450523`.

### URL (Uniform Resource Locator)

- A specific type of URI.
- Identifies **and** locates a resource.
- Components: scheme, domain, port, path, query, fragment.
- Examples:
    - `https://www.example.com/index.html`
    - `ftp://ftp.example.com/file.txt`

```javascript
const url = new URL("https://www.example.com:8080/docs/index.html?id=5#top");
url.protocol; // "https:"   (scheme)
url.hostname; // "www.example.com"
url.port;     // "8080"
url.pathname; // "/docs/index.html"
url.search;   // "?id=5"     (query)
url.hash;     // "#top"      (fragment)
```

### URI vs. URL

| URI | URL |
|---|---|
| Broader term; includes URLs and URNs | A URI that also gives the location and access method |
| May only name a resource | Tells you where and how to get it |

Every URL is a URI, but not every URI is a URL.

### Event Delegation

- Attach a single event listener to a parent element.
- It handles events from its child elements (works because events bubble).
- Improves performance (one listener instead of many) and handles dynamic elements added later.

```javascript
var form = document.querySelector("#registration-form");

form.addEventListener("input", function (event) {
    console.log(event.target); // the child element where the event happened
});
```

> Correction: The original comment "you'll what happening during event" was incomplete. `event.target` is the element that triggered the event (for example, the input being typed in).

- `event.target`: the element where the event started.
- `event.currentTarget`: the element the listener is attached to (here, the form).
- Use `event.target.closest("selector")` to find the child you care about.

```javascript
document.querySelector("#list").addEventListener("click", (event) => {
    const item = event.target.closest("li");
    if (item) console.log("Clicked:", item.textContent);
});
```

**Gotcha:** Delegation only works for events that bubble. It will not work with `focus` or `mouseenter`; use `focusin` or `mouseover` instead.

---

## 3. Event Loop

### What the Event Loop Does

- JavaScript runs on **one thread** with **one call stack**. The event loop lets it handle async work without blocking.
- When a JS program starts, a **Global Execution Context** is created and pushed onto the call stack.
- `setTimeout`, DOM APIs, `fetch`, `localStorage`, `console`, `location` are **not** part of JavaScript itself.
- In browsers they are provided by the **Web APIs**.
- In Node.js they are provided by the **Node.js runtime** (built on libuv), not by V8.
- The event loop continuously monitors:
    1. Call Stack
    2. Microtask Queue
    3. Callback (Task) Queue
- When the call stack is empty, the event loop pushes callbacks from the queues onto the call stack.

> Correction: The original said "in Node.js they are provided by the V8 engine / libuv". V8 only runs JavaScript; it has no `setTimeout` or `fetch`. Node.js itself provides them, using libuv for timers and I/O.

![Event loop: call stack, Web APIs, microtask queue, callback queue](./event-loop.svg)

```javascript
setTimeout(() => {
    console.log("Hello World");
}, 5000);
// (after about 5 seconds) Hello World
```

**How it works:** `setTimeout` hands the callback and timer to the Web API and returns at once. After 5 seconds the callback moves to the callback queue. When the call stack is empty, the event loop pushes it on the stack and it runs.

### How `fetch` Works

```javascript
console.log("Start");

setTimeout(function CBT() {
    console.log("CB Timeout");
}, 5000);

fetch("some_url").then(function CBF() {
    console.log("CB Netflix");
});

console.log("End");
```

Output:

```text
Start
End
CB Netflix
CB Timeout
```

Step by step:

1. `"Start"` is logged (synchronous).
2. `setTimeout` registers `CBT` with a 5-second timer in the Web API.
3. `fetch` starts a network request in the Web API and returns a promise. `CBF` is attached with `.then`.
4. `"End"` is logged. The call stack is now empty.
5. When the network response arrives, the promise resolves and `CBF` goes to the **microtask queue**. It runs: `"CB Netflix"`.
6. After 5 seconds, `CBT` goes to the **callback queue** and runs: `"CB Timeout"`.

> Correction: "CB Netflix" prints first because the request finished **before** the 5-second timer, not only because of queue priority. If the network took longer than 5 seconds, "CB Timeout" would print first. Priority only decides the order between callbacks that are **already waiting** in the queues.

> Correction: `fetch("some_url")` is a placeholder. In Node.js it rejects with "Failed to parse URL", so `CBF` never runs (use a full URL like `https://...`). In a browser, the relative URL is requested and even a 404 response resolves the promise; `fetch` only rejects on network errors.

> Correction: The file also has the earlier `setTimeout(..., 5000)` that logs "Hello World". If the whole file runs, the output is `Start`, `End`, `CB Netflix`, `Hello World`, `CB Timeout`. Both timers have the same delay, so they run in the order they were set.

### Queue Priority

- The microtask queue has **higher priority** than the callback queue.
- Promise callbacks (`.then`, `.catch`, `.finally`) go to the **microtask queue**.
- `setTimeout`, DOM events go to the **callback (task) queue**.
- The callback queue is also called the **task queue** (or macrotask queue).
- The event loop acts as a gatekeeper.
- All microtasks execute **before** any callback queue task.

| Microtask queue | Callback (task) queue |
|---|---|
| `.then` / `.catch` / `.finally`, code after `await` | `setTimeout`, `setInterval` |
| `queueMicrotask()` | DOM events (click, input) |
| `MutationObserver` | `MessageChannel`, `setImmediate` (Node.js) |
| Whole queue is emptied each time | **One** task per loop turn |

> Correction: Precise rule: the loop takes **one** task, runs it, then runs **all** microtasks (including new ones added meanwhile), then the browser may render, then the next task. In Node.js, `process.nextTick` callbacks run even before promise microtasks.

Classic interview question (verified with Node.js):

```javascript
console.log("Start");
setTimeout(() => console.log("timeout 0"), 0);
Promise.resolve()
    .then(() => console.log("micro 1"))
    .then(() => console.log("micro 2"));
queueMicrotask(() => console.log("queueMicrotask"));
console.log("End");

// Start
// End
// micro 1
// queueMicrotask
// micro 2
// timeout 0
```

`micro 2` comes after `queueMicrotask` because it is only queued when `micro 1` finishes.

### Starvation

- If microtask callbacks keep adding new microtasks,
- the callback (task) queue callbacks never execute.
- This situation is called **starvation**.

```javascript
setTimeout(() => console.log("never runs"), 0);

function loop() {
    Promise.resolve().then(loop); // each microtask adds another one
}
loop(); // the page freezes; the timeout never fires
```

**Why:** the microtask queue must be empty before the next task, and it never empties. Rendering is also blocked. A `setTimeout`-based loop does not starve, because each step is a new task.

### Important Notes

- `setTimeout` does **not** guarantee an exact delay. The delay is the **minimum** wait, not the exact time.
- The event loop executes callback queue tasks **only** when the microtask queue is empty (and the call stack is empty).
- Long microtask execution (or any long synchronous code) can delay `setTimeout` callbacks.

```javascript
setTimeout(() => console.log("timeout"), 0);

const start = Date.now();
while (Date.now() - start < 2000) {} // block the stack for 2 seconds

console.log("sync done");
// sync done
// timeout   (after about 2 seconds, not 0 ms)
```

**Gotcha:** `setTimeout(fn, 0)` never runs immediately. It always waits for the current code and all microtasks. Browsers also clamp nested timers (after 5 levels) to at least 4 ms.
