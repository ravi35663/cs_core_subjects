# JavaScript in the Browser

JavaScript runs in the browser alongside HTML and CSS. It reads and changes the page, responds to user actions, works with browser features, and sends network requests.

## Browser and JavaScript Basics

JavaScript is commonly described as interpreted, but modern engines compile and optimize it with a just-in-time (JIT) process while the program runs.

### `void`

`void(expression)` evaluates the expression and always returns `undefined`.

```javascript
void 0; // undefined
```

Older examples used `<a href="javascript:void(0)">` to prevent navigation. A real link should use a normal `href`; for a button that performs no navigation, prefer a `<button>`.

```html
<button id="saveButton" type="button">Save</button>
```

### Events

An event represents something that happened in the browser, such as a click, input change, page load, or key press.

```javascript
const button = document.querySelector("#saveButton");

button.addEventListener("click", () => {
    console.log("Saved");
});
```

Use `preventDefault()` to stop an action the browser would normally perform:

```javascript
form.addEventListener("submit", (event) => {
    event.preventDefault();
    // Validate and submit with fetch().
});
```

Use `stopPropagation()` only when an event should not continue to ancestor elements:

```javascript
child.addEventListener("click", (event) => {
    event.stopPropagation();
    console.log("Child clicked");
});
```

## Window and Document

`window` is the browser's global object. It represents the browser tab or window and contains APIs such as `location`, `history`, `navigator`, and `document`.

`document` is the DOM object for the current HTML page. It is used to find, create, and update elements.

```javascript
window.alert("Hello"); // Same as alert("Hello")
document.getElementById("title");
```

The Browser Object Model (BOM) is a general name for browser APIs outside the DOM, but it is not a single standardized object model. Browser APIs and support can vary.

## BOM and Navigation

### Redirect and URL values

```javascript
window.location.href = "https://www.example.com:8080/path/to/resource?query=example#section";

console.log(window.location.href);     // Full URL
console.log(window.location.protocol); // "https:"
console.log(window.location.hostname); // "example.com"
console.log(window.location.pathname); // "/products"
console.log(window.location.search);   // "?category=books"
console.log(window.location.hash);     // "#details"
```

Read query parameters with `URLSearchParams`:

```javascript
const params = new URLSearchParams(window.location.search);
const clientCode = params.get("clientCode");
```

### Browser history

```javascript
window.history.back();
window.history.forward();
```

## Timers

`setTimeout()` runs once. `setInterval()` runs repeatedly. Store the returned ID if you need to cancel it.

```javascript
const timeoutId = setTimeout(() => {
    console.log("Runs after 2 seconds");
}, 2000);
// Output after 2 seconds: Runs after 2 seconds

clearTimeout(timeoutId);

const intervalId = setInterval(() => {
    console.log("Runs every 2 seconds");
}, 2000);
// Repeated output: Runs every 2 seconds

clearInterval(intervalId);
```

## Reading and Changing the Page

### Change styles

Prefer CSS classes over setting many inline style properties:

```javascript
const title = document.querySelector("#title");
title.style.fontSize = "30px";
title.classList.add("highlight");
```

### Run code after the page is parsed

```javascript
window.addEventListener("DOMContentLoaded", () => {
    // Page elements are available.
});

window.addEventListener("load", () => {
    // Page and its resources have finished loading.
});
```

### Page size

```javascript
const width = window.innerWidth;
const height = window.innerHeight;
```

Use `innerWidth` and `innerHeight` for the current viewport. They include the viewport area used by the page layout.

## Browser Date and String Helpers

Format a date:

```javascript
const today = new Date();
const formatted =
    `${String(today.getMonth() + 1).padStart(2, "0")}/` +
    `${String(today.getDate()).padStart(2, "0")}/` +
    today.getFullYear();
```

For reliable date equality, compare numeric values:

```javascript
const first = new Date();
const second = new Date(first);

console.log(first === second);            // false
console.log(first.getTime() === second.getTime()); // true
```

Convert a date for display in a specific timezone:

```javascript
const utcText = new Date().toLocaleString("en-GB", {
    timeZone: "UTC"
});
```

Check a string prefix and remove surrounding whitespace:

```javascript
"Good morning".startsWith("Good"); // true
"Good morning".startsWith("morning"); // false
" hello ".trim();                  // "hello"
```

## JavaScript Expression Details

Addition between numbers and strings follows left-to-right evaluation:

```javascript
1 + 2 + "3"; // "33"
"3" + 2 + 1; // "321"
1 + "2" + 3; // "123"
```

Use the nullish and logical operators with clear intent:

```javascript
const fallback = value ?? "default"; // Only null or undefined triggers fallback
const orFallback = value || "default"; // Any falsy value triggers fallback
```

The ternary operator can be chained, but a `switch` or separate conditions are often easier to read:

```javascript
const label =
    status === "new" ? "New" :
    status === "pending" ? "Pending" :
    "Complete";
```

`!--x` is the logical NOT operator (`!`) followed by decrement (`--`), not a single JavaScript operator. Parentheses make the intent clearer:

```javascript
x--;
if (!x) {
    // Runs when x is 0.
}
```

## Keyboard and Device Information

Check the Caps Lock modifier from a keyboard or mouse event:

```javascript
input.addEventListener("keydown", (event) => {
    const capsLockOn = event.getModifierState("CapsLock");
    feedback.textContent = capsLockOn ? "Caps Lock is on" : "";
    // The output is "Caps Lock is on" when Caps Lock is active.
});
```

`navigator.userAgent` is no longer reliable for all device detection, especially when a browser sends a desktop-like string. Use feature detection or standards-based APIs where possible.

```javascript
const isCoarsePointer = window.matchMedia("(pointer: coarse)").matches;
```

## Working with Images

Wait for an image to load before reading its dimensions:

```javascript
const image = new Image();

image.onload = () => {
    console.log(image.naturalWidth, image.naturalHeight);
};

image.src = "/images/logo.png";
// Output: width and height of the loaded image
```

## Network Requests

Prefer `fetch()` and asynchronous requests. Avoid synchronous `XMLHttpRequest`; it can block the page and make the interface unresponsive.

```javascript
async function loadMessage() {
    const response = await fetch("/api/message");

    if (!response.ok) {
        throw new Error(`Request failed: ${response.status}`);
    }

    const data = await response.json();
    console.log(data);
}
```

Older callback-based `XMLHttpRequest` code is still found in existing projects:

```javascript
const request = new XMLHttpRequest();

request.open("GET", "/api/message", true);
request.onload = () => {
    if (request.status === 200) {
        console.log(request.responseText);
    }
};
request.send();
```

## Printing and Debugging

Open the browser print dialog:

```javascript
window.print();
```

`debugger` acts like a breakpoint when developer tools are open:

```javascript
function calculateTotal() {
    debugger;
    console.log("Before calculation");
    return 10 + 20;
}

// Output: Before calculation
calculateTotal(); // Returns 30
```

Breakpoints are usually easier because they pause execution at a selected line without changing source code.

## Getters and Setters

Object accessors run functions when a property is read or assigned.

```javascript
const product = {
    price: 100,

    get displayPrice() {
        return `$${this.price}`;
    },

    set displayPrice(value) {
        this.price = Number(value.replace("$", ""));
    }
};

console.log(product.displayPrice); // "$100"
product.displayPrice = "$125";
console.log(product.price);        // 125
```

Define a property with `Object.defineProperty()`:

```javascript
const settings = {};

Object.defineProperty(settings, "theme", {
    value: "light",
    writable: false,
    enumerable: true,
    configurable: true
});

console.log(settings.theme); // "light"
settings.theme = "dark";
console.log(settings.theme); // "light" because it is not writable
```

Getters and setters are useful for validation, computed values, encapsulation, and keeping object behavior in one place.

`uneval()` is not a standard browser API and should not be used for modern JavaScript.

Getters can also update state and setters can accept assigned values:

```javascript
const counter = { value: 0 };

Object.defineProperty(counter, "increment", {
    get() {
        return this.value++;
    }
});

Object.defineProperty(counter, "add", {
    set(value) {
        this.value += value;
    }
});

counter.add = 10;
console.log(counter.increment); // 10
console.log(counter.value);     // 11

// The original counter example:
// Start at 0, add 10, subtract 9.
// Then increment returns 1 and decrement returns 2.
```

## Errors

An `Error` object describes a problem. It usually includes `name` and `message`.

```javascript
try {
    throw new TypeError("Input must be a number");
} catch (error) {
    console.log(error.name);
    console.log(error.message);
} finally {
    console.log("Cleanup complete");
}
```

Reserved words cannot be used as identifiers:

```javascript
const else = "hello"; // SyntaxError
```

Common built-in error types include:

- `Error`
- `EvalError`
- `RangeError`
- `ReferenceError`
- `SyntaxError`
- `TypeError`
- `URIError`

Use `throw` to create an error, `try/catch` to handle it, and `finally` for code that should run in every case.

## Loops

Entry-controlled loops check their condition before executing:

```javascript
for (let index = 0; index < 3; index++) {
    console.log(index);
}

let index = 0;
while (index < 3) {
    console.log(index);
    index++;
}
```

An exit-controlled loop executes once before checking its condition:

```javascript
let index = 0;

do {
    console.log(index);
    index++;
} while (index < 3);
```
