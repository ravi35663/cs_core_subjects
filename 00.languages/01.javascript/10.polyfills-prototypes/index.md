# Prototypes and Polyfills

1. [Prototypes](#1-prototypes) (`prototype.js`)
2. [Polyfills](#2-polyfills) (`polyfills.js`)

## 1. Prototypes

### What is a prototype
- When you create a function, array, object or class, JS links it to a hidden object that holds shared methods and properties. That object is its **prototype**.
- "Everything in JavaScript is an object, directly or indirectly."

> Correction: primitives (`"a"`, `5`, `true`, `null`, `undefined`) are not objects. `"a".toUpperCase()` works because JS wraps the primitive in a temporary `String` object (autoboxing). `typeof "a"` is `"string"`.

### Example with Array
- `arr.push`, `arr.pop` come from `Array.prototype`. Inspect them with `arr.__proto__`.

```js
let arr = [10, 20, 30, 40, 50];
arr.__proto__ === Array.prototype; // true
```

> Correction: `arr.length` is an own property of each array, not inherited (`arr.hasOwnProperty("length")` is `true`).

### Prototype object and the chain
- A prototype is an object holding methods and properties for a type, function or class.
- `arr.__proto__` is an object; `arr.__proto__.__proto__` is also an object (`Object.prototype`). This continues until the prototype is `null`.

![Prototype chain of an array, a Person instance and a function](prototype-chain.svg)

### Object prototype
```js
let obj = { name: "Ravi", city: "Motihari" };
obj.__proto__ === Object.prototype;   // true
obj.__proto__.__proto__ === null;     // true
```
- `Object.prototype` is the top-level prototype. Every chain ends there, which is why everything behaves like an object.

> Added: exception - `Object.create(null)` makes an object with no prototype (no `toString`, no `hasOwnProperty`); used for clean dictionaries.

### Function prototype
```js
function fun() {}
fun.__proto__ === Function.prototype;                 // true
Function.prototype.__proto__ === Object.prototype;    // true
```

### Why the name `__proto__`
- The odd name is on purpose, to avoid clashes with user property names.

### Internal `[[Prototype]]` link
- Every object has an internal `[[Prototype]]` slot. It points to another object (usually `Object.prototype`) or `null`. `__proto__` is a getter/setter for it.

### `Object.prototype` methods
- `toString()`, `hasOwnProperty()`, `valueOf()` - available to all objects through the chain.

> Added: prefer `Object.hasOwn(obj, key)` (ES2022); it also works on `Object.create(null)` objects.

### Prototype chaining
- How JS looks up a property: own object -> its prototype -> prototype's prototype -> ... until `null`, then returns `undefined`.
- How it works: reads walk the chain; writes (`obj.x = 1`) always create an own property and shadow the inherited one.

### Prototypal inheritance
- One object inherits properties from another via the prototype link.
- Do not change `__proto__` directly; it de-optimises the engine (slow).

> Added: set the prototype at creation with `Object.create(proto)`. `Object.setPrototypeOf(obj, proto)` exists but has the same performance cost.

```js
const animal = { eats: true };
const dog = Object.create(animal);
dog.eats;                    // true (inherited)
dog.hasOwnProperty("eats");  // false
```

### Constructor function and prototype
- Methods on `Constructor.prototype` are shared by all instances (one copy in memory, not one per object).

```js
function Person(name) {
    this.name = name;
}

// Methods added to prototype are shared by all instances
Person.prototype.sayHello = function () {
    console.log("Hello, My name is", this.name);
};

// Creating instances
var person1 = new Person("Alice");
var person2 = new Person("Bob");

person1.sayHello(); // Hello, My name is Alice
person2.sayHello(); // Hello, My name is Bob
```

- How `new` works: creates `{}`, sets its `[[Prototype]]` to `Person.prototype`, runs `Person` with `this` = the new object, returns it (unless the function returns an object).

> Added: ES6 `class` is syntax over the same mechanism - class methods go on `Person.prototype`.

### Prototype chain (definition)
- Builds new objects from existing ones; similar to inheritance in class-based languages.
- Instance prototype: `obj.__proto__` or `Object.getPrototypeOf(obj)`. Constructor prototype: `Constructor.prototype`. Chain ends at `null`.

### Standard way to access the prototype
```js
const person = { name: "Ravi" };
person.__proto__.__proto__; // null (person -> Object.prototype -> null)
// Object.getPrototypeOf(person);   // Object.prototype
```

> Correction: `__proto__` is not "non-standard". It was standardised in ES2015 (Annex B, legacy) and is deprecated. `Object.getPrototypeOf` / `Object.setPrototypeOf` are the preferred APIs.

### `__proto__` vs `prototype`
- `__proto__`: the actual object used in the lookup chain.
- `prototype`: a property of constructor functions, used to set `__proto__` of objects made with `new`.

```js
new Employee().__proto__ === Employee.prototype; // true
new Employee().prototype === undefined;          // true
```

| Feature | `prototype` | `__proto__` |
|---|---|---|
| Found on | Constructor functions (and classes) | All objects (except `Object.create(null)`) |
| Purpose | Share methods, save memory | Lookup chain link |
| Standard since | ES1 | ES2015 (Annex B, legacy) |
| Usage | Common | Rare; use `Object.getPrototypeOf` |

> Correction: the source said `prototype` is ES6 and `__proto__` is ES5; `prototype` has existed since ES1 and `__proto__` was only standardised in ES2015.

> Added: arrow functions and class/object methods have no `prototype` (`(() => {}).prototype` is `undefined`), so they cannot be used with `new`.

### Semicolon use case
- A missing semicolon can join two lines into one expression and cause a runtime error.

```js
var fn = (function () {
    console.log("Top function");
})(
    function () {}
)();
// Top function
// TypeError: (intermediate value)(...) is not a function
```
- JS passes the second function as an argument to the first IIFE. That returns `undefined`, and the final `()` calls `undefined`.

> Correction: the error happens because automatic semicolon insertion does **not** add a `;` when the next line starts with `(`, `[` or a template literal. Fix: end the first statement with `;`.

### Detect browser language
```js
var language =
    (navigator.languages && navigator.languages[0]) ||
    navigator.language ||
    navigator.userLanguage;

console.log(language); // e.g. en-US
```
- `navigator.userLanguage` is an old IE-only fallback. Node 21+ also has `navigator.language`.

### Detect JavaScript disabled
- Use the `<noscript>` tag.

> Correction: `<noscript>` content is HTML that is shown when JS is disabled; it is not code that runs.

```html
<noscript>Please enable JavaScript.</noscript>
```

## 2. Polyfills

### Why polyfills
- New JS and browser features are not supported at once by older browsers.
- Polyfills let us use modern features there, keeping backward compatibility.

### What is a polyfill
- JS code (or a plugin) that provides a feature the browser should support natively but does not.

> Added: a polyfill adds missing **APIs** (`Promise`, `Array.prototype.includes`). New **syntax** (arrow functions, `class`, `?.`) cannot be polyfilled; it needs a transpiler such as Babel. core-js is the common polyfill library.

### Common browser features where polyfills are used
- SVG, Canvas, Web Storage (`localStorage` / `sessionStorage`), Video, CORS, HTML5 elements, CSS responsive design modules, Accessibility / ARIA, WebSockets, Geolocation, browser state management and more.

> Correction: CORS is a browser security rule enforced with server headers; it cannot be truly polyfilled (old workarounds were JSONP or proxies).

### Polyfill example: ES6 `String.prototype.startsWith`
- Adds `startsWith` only if it does not exist.

```js
if (!String.prototype.startsWith) {
    String.prototype.startsWith = function (searchString, fromPosition) {
        fromPosition = fromPosition || 0;
        return this.substr(fromPosition, searchString.length) === searchString;
    };
}

let str = "Hello World";
let subString = "Hello";
console.log(str.startsWith(subString, 0)); // true
```

> Correction: `substr` is deprecated (legacy, Annex B). Use `this.slice(fromPosition, fromPosition + searchString.length)` or `this.indexOf(searchString, fromPosition) === fromPosition`.

### Polyfill example: Web Storage
- Provides `localStorage` and `sessionStorage` if unavailable.

```js
if (
    typeof window.localStorage === "undefined" ||
    typeof window.sessionStorage === "undefined"
) (function () {
    var data = {};

    var Storage = function () {
        return {
            length: 0,
            clear: function () {
                data = {};
            },
            getItem: function (key) {
                return data[key] === undefined ? null : data[key];
            },
            key: function (i) {
                var ctr = 0;
                for (var k in data) {
                    if (ctr === i) return k;
                    ctr++;
                }
                return null;
            },
            removeItem: function (key) {
                delete data[key];
                this.length--;
            },
            setItem: function (key, value) {
                data[key] = value + "";
                this.length++;
            }
        };
    };

    if (typeof window.localStorage === "undefined") {
        window.localStorage = new Storage();
    }
    if (typeof window.sessionStorage === "undefined") {
        window.sessionStorage = new Storage();
    }
})();
```

> Correction: browser-only. In Node, `window` is not defined, so this throws `ReferenceError: window is not defined` and stops the rest of the file. Guard with `typeof window !== "undefined" &&`.

> Correction: bugs in this polyfill - (1) both storages share one `data` object (move `var data = {}` inside `Storage`); (2) `clear` does not reset `length`; (3) `setItem` on an existing key and `removeItem` on a missing key both change `length` wrongly; (4) data is in memory only, so it is not persisted like real `localStorage`.

### Key points
- Polyfills are written in JS and support modern features in older browsers.
- They must not override native implementations: always feature-detect first (`if (!X.prototype.y)`).

> Added: extending built-in prototypes in app code is risky - name clashes with future standards (the `Array.prototype.flatten` / "smoosh" issue) and added methods are enumerable, so they show up in `for...in` (see below).

### Custom polyfill: `Array.prototype.map`
- `myMap` replicates `Array.prototype.map`.

```js
const arr = [..."123456789"];
console.log(arr); // ['1','2','3','4','5','6','7','8','9']

Array.prototype.myMap = function (callback) {
    const newArr = [];
    for (let i = 0; i < this.length; i++) {
        newArr.push(callback(this[i]));
    }
    return newArr;
};
```

### Custom polyfill: `Array.prototype.filter`
- `myFilter` replicates `Array.prototype.filter`.

```js
Array.prototype.myFilter = function (callback) {
    const filteredArr = [];
    for (let i = 0; i < this.length; i++) {
        if (callback(this[i])) {
            filteredArr.push(this[i]);
        }
    }
    return filteredArr;
};
```

### Using custom polyfills
```js
const myMapResult = arr.myMap(item => Number(item));
const myFilterResult = myMapResult.myFilter(item => item % 2 === 0);

console.log("My mapped result is", myMapResult);       // My mapped result is [1, 2, 3, 4, 5, 6, 7, 8, 9]
console.log("My filtered result is", myFilterResult);  // My filtered result is [2, 4, 6, 8]
```

> Added: the real `map`/`filter` call `callback(element, index, array)`, accept a `thisArg`, and skip holes (`[1, , 3].map(x => x * 2)` -> `[2, <empty>, 6]`). A closer version: `if (i in this) newArr[i] = callback.call(thisArg, this[i], i, this);`. Time O(n), extra space O(n).

> Added: `for (const k in [1, 2])` now also logs `myMap` and `myFilter`. Define them with `Object.defineProperty(Array.prototype, "myMap", { value: fn, enumerable: false })` to avoid that.

> Added: gotcha - `["1", "2", "3"].map(parseInt)` gives `[1, NaN, NaN]` because `parseInt` receives the index as the radix.

> Added: interviewers also ask for `reduce` and `Function.prototype.bind` polyfills:

```js
Array.prototype.myReduce = function (callback, initialValue) {
    let i = 0;
    let acc = initialValue;
    if (arguments.length < 2) {
        if (this.length === 0) throw new TypeError("Reduce of empty array with no initial value");
        acc = this[0];
        i = 1;
    }
    for (; i < this.length; i++) {
        acc = callback(acc, this[i], i, this);
    }
    return acc;
};
[1, 2, 3].myReduce((a, b) => a + b); // 6

Function.prototype.myBind = function (context, ...args) {
    const fn = this;
    return function (...rest) {
        return fn.apply(context, [...args, ...rest]);
    };
};
```
