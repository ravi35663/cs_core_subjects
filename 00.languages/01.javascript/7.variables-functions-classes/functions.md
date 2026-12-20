# Functions

Hoisting and TDZ in full: [variables-scope-hoisting.md](variables-scope-hoisting.md).

> Correction: The source file does not run. `let a` and `function a` clash: `SyntaxError: Identifier 'a' has already been declared`. Run the examples below separately.

## Types of Functions

```js
// Normal function (function statement / declaration)
function myFun() {}

// Arrow function
const myArrowFun = () => {};

// Anonymous function (no name after `function`), stored in a variable
const greetings = function () {
    console.log("Hello World");
};
const anon = function () {
    console.log("This is Anonymous function");
};

// Named function expression
let x = function y() {
    console.log("Named function");
};
x(); // Named function
y(); // ReferenceError: y is not defined
```

- **Gotcha:** `y` exists only inside its own body (useful for recursion and stack traces). `x.name` is `"y"`; `anon.name` is `"anon"`, taken from the variable.

### Function statement vs expression

```js
function a() {
    console.log("First function");
}

const b = () => {
    console.log("Function Expression");
};
```

| | Statement (`a`) | Expression (`b`) |
|---|---|---|
| Starts with `function` as a statement | Yes | No, used as a value |
| Name | Required | Optional |
| Call before its line | Works | `ReferenceError` (`const`/`let`), `TypeError` (`var`) |

## Arrow (Lambda) Functions

Short syntax for function expressions.

```js
const arr = () => {
    console.log("This is arrow function");
};
arr();     // This is arrow function
new arr(); // TypeError: arr is not a constructor
```

### Normal vs arrow

| | Normal | Arrow |
|---|---|---|
| `this` | Set by how it is called | Taken from the outer scope |
| `arguments`, `super`, `new.target` | `arguments` and `new.target` always; `super` in methods | None of its own |
| Constructor (`new`) | Yes | No (has no `prototype`) |
| `call` / `apply` / `bind` change `this` | Yes | No |
| Use for | Object methods, constructors | Callbacks, keeping the outer `this` |

```js
function reg(x, y) {
    console.log(arguments);
}
reg(10, 20); // [Arguments] { '0': 10, '1': 20 }

// Arrow function (no arguments object)
const arrow = () => {
    console.log(this);
};
arrow(); // {} in a CommonJS file
```

> Added: In an arrow function use rest parameters: `(...args) => args`. `arguments` there refers to the outer function's object, or throws `ReferenceError` if there is none (in a CommonJS file it is the module wrapper's).

## this in Arrow Functions

An arrow function has no own `this`; every nested arrow uses the same outer `this`.

```js
// CommonJS file
console.log("This value is", this); // This value is {}

const person = () => {
    this.name = "sumit";
    this.age = 25;
    console.log("Person is called", this);

    const getInfo = () => {
        console.log("get info is called", this);
        const againGetInfo = () => {
            console.log("Again get info is called", this);
        };
        againGetInfo();
    };
    getInfo();
};

person();
// Person is called { name: 'sumit', age: 25 }
// get info is called { name: 'sumit', age: 25 }
// Again get info is called { name: 'sumit', age: 25 }
console.log("this object in outer function", this);
// this object in outer function { name: 'sumit', age: 25 }
```

> Added: Top-level `this` depends on where the code runs:

| Environment | Top-level `this` | `person()` above |
|---|---|---|
| Node CommonJS | `module.exports` (`{}`) | Adds properties to `module.exports` |
| ES module | `undefined` | `TypeError: Cannot set properties of undefined (setting 'name')` |
| Browser script | `window` | Sets `window.name`, `window.age` (not verified) |

> Correction: `import.meta` in the source makes Node treat the file as an ES module, so there `this` is `undefined` and `person()` throws.

> Added: Interview gotcha: an arrow as an object method does not get the object.

```js
const obj = {
    city: "Delhi",
    normal() { console.log(this.city); },
    arrow: () => console.log(this.city),
};
obj.normal(); // Delhi
obj.arrow();  // undefined
```

## First Class Functions

Functions are treated like any other value: they can be assigned, passed and returned.

```js
function demo(fn) {
    fn();
    return () => console.log("Hello World");
}
demo(() => console.log("Hi"))();
// Hi
// Hello World
```

```js
// Browser only (in Node: ReferenceError: document is not defined)
const handler = () => console.log("This is a click handler function");
document.addEventListener("click", handler);
```

## First Order vs Higher Order Functions

| | First order | Higher order |
|---|---|---|
| Rule | Does not accept or return a function | Accepts a function or returns one (or both) |
| Examples | `firstOrder` | `map`, `filter`, `reduce`, `forEach`, `sort`, `setTimeout` |

```js
const firstOrder = () => console.log("I am a first order function!");

const firstOrderFunc = () => {
    console.log("Hello, I am a First order function");
};
const higherOrder = (fn) => fn();
higherOrder(firstOrderFunc); // Hello, I am a First order function
```

- First **class** is a language feature; first **order** describes one function.

## Unary Function

Accepts exactly one argument.

```js
const unaryFunction = (a) => console.log(a + 10);
unaryFunction(10); // 20
```

> Added: Why it matters: `map` passes `(item, index, array)`, and `parseInt` takes the index as its radix.

```js
console.log(["1", "2", "3"].map(parseInt)); // [1, NaN, NaN]
console.log(["1", "2", "3"].map(Number));   // [1, 2, 3]
```

## Currying

Converts a multi-argument function into a chain of unary functions.

```js
const multiArgFun = (a, b, c) => a + b + c;
console.log(multiArgFun(10, 20, 30)); // 60

const curryUnaryFunction = (a) => (b) => (c) => a + b + c;
console.log(curryUnaryFunction(1)(2)(3)); // 6
```

- **How it works:** each returned function remembers earlier arguments through a closure.

> Added: Partial application fixes some arguments and takes the rest together: `multiArgFun.bind(null, 10)(20, 30)` gives `60`.

> Added: Generic `curry` (common interview task). It also accepts several arguments per call.

```js
const curry = (fn) => function curried(...args) {
    return args.length >= fn.length
        ? fn(...args)
        : (...more) => curried(...args, ...more);
};
const add = curry((a, b, c) => a + b + c);
console.log(add(1)(2)(3), add(1, 2)(3)); // 6 6
```

## Pure vs Impure Functions

- **Pure:** no side effects; same input gives same output. Easy to test and memoize.
- **Impure:** modifies external state.

> Added: Reading changing external state (`Date.now()`, `Math.random()`) or doing I/O is also impure.

```js
let numberArray = [];

const impureAddNumber = (number) => numberArray.push(number);
const pureAddNumber = (number) => (arr) => arr.concat([number]);
console.log(impureAddNumber(6));            // 1 (push returns the new length)
console.log(numberArray);                   // [6]
console.log(pureAddNumber(7)(numberArray)); // [6, 7]
console.log(numberArray);                   // [6] (unchanged)
```

## Array Sorting

```js
var months = ["Aug", "Sep", "Jan", "June"];
months.sort();
console.log(months); // ['Aug', 'Jan', 'June', 'Sep'] (alphabetical)

let numbers = [1, 2, 5, 3, 4];
numbers.sort((a, b) => b - a);
console.log(numbers); // [5, 4, 3, 2, 1]

numbers.sort((a, b) => a - b);
console.log(numbers); // [1, 2, 3, 4, 5]

numbers.reverse(); // [5, 4, 3, 2, 1]
```

- **How it works:** a negative comparator result puts `a` first, a positive one puts `b` first.
- **Gotcha:** the default sort compares strings: `[10, 9, 1].sort()` gives `[1, 10, 9]`.
- `sort` and `reverse` change the original array; `toSorted` and `toReversed` (ES2023) return a new one.
- **Complexity:** `sort` is O(n log n) in practice, `reverse` is O(n).

## Find Min and Max

### With Math

```js
var marks = [50, 20, 70, 60, 45, 30, 70];

function findMax(arr) {
    return Math.max.apply(null, arr);
}
function findMin(arr) {
    return Math.min.apply(null, arr);
}

console.log("Max:", findMax(marks)); // Max: 70
console.log("Min:", findMin(marks)); // Min: 20
```

- `apply` spreads the array into arguments; the modern form is `Math.max(...arr)`.
- **Gotcha:** very large arrays throw `RangeError` (too many arguments); use a loop or `reduce`. `Math.max()` with no arguments is `-Infinity`.

### Without Math

```js
function findMaxElement(arr) {
    let max = -Infinity;
    let i = 0;
    while (arr[i] !== undefined) {
        if (arr[i] > max) max = arr[i];
        i++;
    }
    return max;
}

function findMinElement(arr) {
    let min = Infinity;
    let i = 0;
    while (arr[i] !== undefined) {
        if (arr[i] < min) min = arr[i];
        i++;
    }
    return min;
}

console.log(findMaxElement([50, 20, 70])); // 70
console.log(findMinElement([50, 20, 70])); // 20
```

> Correction: The loop stops at the first `undefined` or empty slot, so `findMaxElement([1, undefined, 9])` returns `1`. Use `while (i < arr.length)`; it returns `9`.

- **Complexity:** O(n) time, O(1) space.

## Empty Statement

A lone semicolon means "do nothing". Useful for loops with an empty body.

```js
let a = [];
for (let i = 0; i < 10; a[i++] = 0);
console.log(a); // [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
```

- **Gotcha:** an accidental one, `if (ok); { run(); }`, always runs the block.

## Module Metadata

`import.meta` gives information about the current module.

```js
console.log(import.meta); // Node: { dirname, filename, main, resolve, url } (varies by version)
```

> Correction: It works only in ES modules. In CommonJS it is `SyntaxError: Cannot use 'import.meta' outside a module`.

## Constructor Function

Called with `new` to create objects. `count` is private through a closure; only the methods can reach it.

```js
function Counter() {
    var count = 10;

    this.incrementCounter = function () {
        count++;
    };

    this.decrementCounter = function () {
        count--;
    };

    this.displayCounter = function () {
        console.log("Display count", count);
    };
}

var counter_1 = new Counter();
counter_1.decrementCounter();
counter_1.incrementCounter();
counter_1.displayCounter();   // Display count 10
console.log(counter_1.count); // undefined (private)
```

- **How `new` works:** create an empty object, link it to `Counter.prototype`, run the function with `this` set to it, return it (unless the function returns another object).
- **Gotcha:** without `new`, `this` is the global object in sloppy mode (methods leak there) or `undefined` in strict mode (`TypeError`).
- Methods set on `this` are copied per instance; methods on `Counter.prototype` are shared but cannot see `count`.

## Functions Are Objects

Functions can hold properties and methods.

```js
function fn(x) {}
fn.name = "John";            // ignored: name is read-only
fn.profile = function () {}; // works
console.log(fn.name);        // fn
console.log(typeof fn);      // function
```

> Correction: `fn.name = "John"` does not rename the function. It fails silently in sloppy mode and throws `TypeError` in strict mode and ES modules. `Object.defineProperty(fn, "name", { value: "John" })` works.

### length, name, prototype

```js
function sum(num1, num2, num3, num4) {
    return num1 + num2 + num3 + num4;
}
console.log(sum.length); // 4

function personInfo(name, age, address) {
    console.log(name, age, address);
}
console.log(personInfo.prototype); // {} (its hidden `constructor` points to personInfo)
console.log(personInfo.name);      // personInfo
console.log(personInfo.length);    // 3: number of parameters
```

> Correction: `length` counts only parameters before the first default or rest one: `((a, b = 1, c) => 0).length` is `1`.

- `personInfo.prototype` becomes the prototype of objects made with `new personInfo()`; the function's own prototype is `Function.prototype`.
