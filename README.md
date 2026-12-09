# dice_logic

A general-purpose Python library for fundamental dice rolling and dice generation.

dice_logic provides standard dice functionality, statistical summaries and custom dice-face generation. It is designed to be modular, reusable and independent of application-specific functionality.

The package provides the foundational dice operations used by other Python applications and specialized packages.


## Features

- Standard dice rolling.
- Generation of multiple dice results.
- Lazy dice generation through iterators.
- Statistical summaries of dice sets.
- Sixteen supported dice types: 
  - `STANDARD` 
  - `ODD` 
  - `EVEN` 
  - `PRIME`
  - `COMPOSITE` 
  - `FACTORIAL` 
  - `TRIANGULAR` 
  - `FIBONACCI` 
  - `SQUARE` 
  - `CUBE`
  - `POWER_2` and `POWER_3`
  - `MULTI_3`, `MULTI_5`, `MULTI_7`, `MULTI_10`
- Generation of custom dice faces based on the selected dice type.
- Input validation for dice parameters.


## Project objectives

The main objective is to provide a reliable and reusable Python library for fundamental dice generation and rolling, with a clear and maintainable architecture.

`dice_logic` is responsible for:

- Fundamental dice types and their definitions.
- Dice-face generation.
- Basic dice rolling.
- Multiple dice operations.
- Dice set generation and integration with statistical analysis.
- Input validation.
- Statistical analysis of generated dice results.

Specialized dice-generation mechanisms are maintained separately to keep the foundational library focused and independent.


## Related projects

dice_logic is designed to serve as an independent foundation for other applications and Python packages.

### balanced_dice

`balanced_dice` is an independent Python package providing specialized balanced dice generation functionality.

It depends on `dice_logic` for fundamental dice functionality and input validation.

It includes:

- Balanced dice generators.
- Continuous balanced dice streams.
- Deck generation and randomization.
- Reset markers.
- Carry-over behaviour.


The dependency direction is intentionally one-way:

```
balanced_dice
      |
      v
  dice_logic
```

### Application integrations

Current integrations include:

- A FastAPI application exposing dice functionality through HTTP endpoints.
- A browser-based client built with HTML, CSS and vanilla JavaScript.

Other applications and specialized packages can use dice_logic as their foundational dice library.

The library itself remains independent of application-specific functionality and external runtime dependencies.


## Project structure

The project follows a `src` layout, separating the package source code from its test suite.

```
dice_logic/
│   .gitignore
│   LICENSE
│   pyproject.toml
│   README.md
│
├───src/
│   └───dice_logic/
│       │   __init__.py
│       │   constants.py
│       │   core.py
│       │   dice_statistics.py
│       │   face_generation.py
│       │   iteration.py
│       │   types.py
│       └───validation.py
│
└───tests/
    │   constants.py
    │   test_core.py
    │   test_dice_statistics.py
    │   test_face_generation.py
    │   test_iteration.py
    │   test_public_api.py
    │   test_types.py
    └───test_validation.py
```

### Package organization

The package is organized into several functional modules:

- `core.py`: Provides the fundamental dice rolling operations and integrates dice generation with statistical analysis.
- `dice_statistics.py`: Calculates statistical summaries for dice sets.
- `face_generation.py`: Generates possible faces for the supported dice types.
- `iteration.py`: Provides lazy dice generation through iterators.
- `types.py`: Defines the `DiceType` enumeration and `DiceSet` TypedDict.
- `constants.py`: Contains package-level constants.
- `validation.py`: Provides input validation helpers.

The test suite mirrors the functional organization of the package, with additional shared test data in `tests/constants.py`.


## Roadmap

### Version 0.3.5

The last release before the architectural separation.

This version provides the original dice functionality, including the balanced generation mechanisms that were subsequently extracted into a separate package.
 
### Version 0.4.0

This release establishes a clearer separation between fundamental dice functionality and specialized balanced dice generation.

Changes include:

- Keep `dice_logic` focused on fundamental dice generation, rolling and statistical calculations.
- Extracted balanced dice generators and continuous dice streams into the independent `balanced_dice` package.
- Establish clearly defined responsibilities and public APIs for both packages.
- Maintain independent package versions, tests and development environments.
- Preserve the one-way dependency from `balanced_dice` to `dice_logic`.
- Preserve the original `dice_logic` Git history.
 
### Version 1.0.0

The first major stable release will aim to provide:

- A mature and reliable dice-generation library.
- A clearly defined and stable public API.
- Comprehensive documentation.
- Complete test coverage.
- Well-defined package responsibilities.
- A stable foundation for integration into other Python applications.

### Future development (post-1.0.0)

Future development may include:

- Additional dice types and mathematical number sequences.
- Improvements to existing dice-generation functionality.
- Further improvements to modularity and interoperability with related packages.

Specialized generation mechanisms will remain outside the responsibility of the foundational dice_logic package.


## Requirements

- Python 3.11 or newer.
- No external runtime dependencies.

The package uses Hatchling as its build backend.

For development and testing, pytest is used.


## Installation

### Install from source

Clone the repository:

```bash
git clone <repository-url>
cd dice_logic
```

### Standard installation 

Install the package without development dependencies:

```bash
python -m pip install .
```


### Development installation

For development, install the package together with its development dependencies:

**Note:** The `--group` option requires pip 25.1 or newer.

```bash
python -m pip install --group dev -e .
```

Editable installation allows changes to the source code to be used immediately without reinstalling the package.

Development dependencies are defined in `pyproject.toml`.

### Run the tests

Run the test suite from the project root:

```bash
python -m pytest
```


## Usage

### Importing

The main functionality is exposed through the `dice_logic` package.

Import the required functions from `dice_logic`:

```python
from dice_logic import (
    throw_die,
    throw_dice,
    throw_set,
    get_die_faces,
    DiceSet,
    DiceType,
)
```

`DiceSet` is a `TypedDict` describing the structure of the dictionary returned by `throw_set()`.

It provides static typing information for IDEs and static type checkers, but does not enforce the structure at runtime.

### Throwing a single die

Use `throw_die()` to generate a single random dice result.

```python
result = throw_die()
print(result)
```

By default, a six-sided die is used. 

You can specify a different number of sides:

```python
result = throw_die(sides=20)
```

### Dice types

In addition to standard dice, `dice_logic` supports several specialized dice types.

The optional `dice_type` parameter is available in all standard dice functions:

- `throw_die()`
- `gen_dice()`
- `throw_dice()`
- `throw_set()`
- `get_die_faces()`

The supported types are defined by the `DiceType` enumeration:


| Dice type | Possible results (4 faces) | 
|---|---|
| STANDARD	| 1, 2, 3, 4 |
| ODD | 1, 3, 5, 7 |
| EVEN	| 2, 4, 6, 8 |
| PRIME |  2, 3, 5, 7 |
| COMPOSITE	| 4, 6, 8, 9 |
| FACTORIAL	| 1, 2, 6, 24 |
| TRIANGULAR | 1, 3, 6, 10 |
| FIBONACCI	| 1, 2, 3, 5 |
| SQUARE | 1, 4, 9, 16 |
| CUBE | 1, 8, 27, 64 |
| POWER_2 |	1, 2, 4, 8 |
| POWER_3 |	1, 3, 9, 27 |
| MULTI_3 |	3, 6, 9, 12 |
| MULTI_5 |	5, 10, 15, 20 |
| MULTI_7 | 7, 14, 21, 28 |
| MULTI_10 | 10, 20, 30, 40 |


The `sides` parameter determines the number of possible results, rather than the highest numerical value.

For example, an odd four-face die produces four possible results: 1, 3, 5 and 7.

Similarly, a six-face prime die produces six prime numbers:

``` python
[2, 3, 5, 7, 11, 13]
```

### Specifying a dice type

Dice types can be specified using either the `DiceType` enumeration or their corresponding string values.

```python
from dice_logic import DiceType, throw_die

# Using the enumeration
result = throw_die(sides=4, dice_type=DiceType.ODD)

# Using a string
result = throw_die(sides=4, dice_type="odd")
```

The `dice_type` parameter is supported by all standard dice functions:
- `throw_die()`
- `gen_dice()` 
- `throw_dice()` 
- `throw_set()` 
- `get_die_faces()`.

For example: 

```python
dice_data = throw_set(
    quantity=10,
    sides=6,
    dice_type=DiceType.PRIME,
)

print(dice_data["rolls"])
print(dice_data["total"])
```

### Inspecting possible dice faces

Use `get_die_faces()` to retrieve all possible results for a given dice configuration without performing a roll.

```python
from dice_logic import DiceType, get_die_faces

faces = get_die_faces(sides=6, dice_type=DiceType.PRIME)

print(faces)
```

Example output:

```python
[2, 3, 5, 7, 11, 13]
```

This function is useful when the possible outcomes need to be inspected before generating dice results.

It also provides a convenient way to examine the mathematical sequences used by the different dice types.

### Generating multiple dice results

Use `gen_dice()` to generate multiple dice results through an iterator.

**Note:** `gen_dice()` is a lazy generator. Its input validation takes place when iteration begins rather than when the generator is created.

```python
for result in gen_dice(quantity=5, sides=6):
    print(result)
```

The generator yields one result at a time, making it suitable for situations where results should be processed individually.

A dice type can also be specified:

```python
for result in gen_dice(
    quantity=5,
    sides=6,
    dice_type=DiceType.FIBONACCI,
):
    print(result)
```

### Throwing multiple dice

Use `throw_dice()` to generate multiple results and return them as a list.

```python
results = throw_dice(quantity=5, sides=10)

print(results)
```

Example output:

```python
[3, 8, 1, 10, 6]
```

Specialized dice types are supported as well:


```python
results = throw_dice(
    quantity=5,
    sides=6,
    dice_type=DiceType.TRIANGULAR,
)
```

### Generating a dice set with statistics

Use `throw_set()` to generate dice results together with statistical information.

```python
dice_data: DiceSet = throw_set(quantity=5, sides=6)

print(dice_data)
```

Internally, `throw_set()` delegates the statistical calculations
to the `dice_statistics` module.

This separates dice generation from statistical analysis and
allows the statistical functionality to be maintained and tested
independently.

The returned dictionary contains:

| Key | Type | Description | 
|---|---|---|
| `count` | int | Number of dice rolled |
| `sides` | int | Number of sides per die |
| `rolls` | list[int] | Individual dice results |
| `high` | int | Highest result |
| `low` | int  | Lowest result |
| `total` | int  | Sum of all results |
| `math_average` | float | Mathematical average |
| `int_average` | int | Integer part of the average |
| `roll_modulus` | int | Remainder of the integer division |
| `math_median` | int \| float | Mathematical median |
| `int_median` | int | Median rounded down |
| `fractional_median` | bool | Indicates whether the median has a fractional component |

Individual values can be accessed using their dictionary keys:

```python
print(dice_data["rolls"])
print(dice_data["total"])
print(dice_data["math_average"])
print(dice_data["math_median"])
```
The function also supports specialized dice types:

```python
dice_data = throw_set(
    quantity=10,
    sides=6,
    dice_type=DiceType.FIBONACCI,
)

print(dice_data["rolls"])
print(dice_data["math_average"])
print(dice_data["math_median"])
```

## Integration example

`dice_logic` is designed to be integrated into other Python applications without introducing application-specific dependencies into the library.

The following example demonstrates how the separate `dice_api` project uses `dice_logic` with FastAPI to expose dice functionality through HTTP endpoints.


### Integration with `dice_api`

Import the required functionality and initialize the FastAPI application:

```python
from fastapi import FastAPI
from dice_logic import throw_dice, throw_set

app = FastAPI()
```

#### Rolling multiple dice

The following endpoint generates multiple dice results and returns them as JSON:

```python
@app.get("/roll_dice/")
@app.get("/roll_dice/{amount}")
@app.get("/roll_dice/{amount}/{sides}")
def roll_dice(amount: int = 1, sides: int = 6):
    rolls = throw_dice(amount, sides)
    return {"rolls": rolls}
```

#### Available endpoint variations

These are the available endpoint variations:

| Endpoint | Description |
|---|---|
| `/roll_dice/` | Rolls one six-sided die |
| `/roll_dice/5` | Rolls five six-sided dice |
| `/roll_dice/5/10` | Rolls five ten-sided dice |

Example JSON response:

```json
{
    "rolls": [3, 8, 1, 10, 6]
}
```

The following endpoint generates multiple dice results using the first six prime numbers as possible outcomes:

```python
from dice_logic import DiceType, throw_dice


@app.get("/roll_special_dice/")
def roll_special_dice(
        quantity: int = 5,
        sides: int = 6,
        dice_type: DiceType = DiceType.PRIME,
):
    return {
        "rolls": throw_dice(
            quantity=quantity,
            sides=sides,
            dice_type=dice_type,
        )
    }
```

#### Generating a dice set with statistics

This endpoint uses `throw_set()` to generate dice results together with statistical information:

```python
@app.get("/dice_set/")
@app.get("/dice_set/{amount}")
@app.get("/dice_set/{amount}/{sides}")
def dice_set(amount: int = 1, sides: int = 6):
    dice_stats = throw_set(amount, sides)
    return {"dice_set": dice_stats}
```



Available endpoint variations:

| Endpoint | Description |
|---|---|
| `/dice_set/` | Generates statistics for one six-sided die |
| `/dice_set/5` | Generates statistics for five six-sided dice |
| `/dice_set/5/10` | Generates statistics for five ten-sided dice |

FastAPI automatically converts the returned dictionaries and lists into JSON responses.


#### Application architecture

In this integration:

- `dice_logic` handles dice generation and statistical calculations.
- FastAPI handles HTTP routing and response delivery.
- The frontend or other applications can consume the API through HTTP requests.

The new `dice_type` parameter supported by the standard dice functions can also be exposed through an application interface when required.

This separation keeps the dice library independent of the application layer and allows it to be reused in other Python projects.


## Input validation

The dice functions validate their input parameters before generating dice results.

### Standard dice functions

The standard dice functions apply the following validation rules:

- `quantity` must be an integer between 1 and 99.
- `sides` must be an integer between 2 and 120.
- `dice_type` must be a valid `DiceType` enumeration member or its corresponding string value.
 
Supported dice type strings are:

- "standard"
- "odd"
- "even"
- "prime"
- "composite"
- "factorial"
- "triangular"
- "fibonacci"
- "square"
- "cube"
- "power_2"
- "power_3"
- "multi_3"
- "multi_5"
- "multi_7"
- "multi_10"
 
Invalid parameter types raise `TypeError`, while integer values outside the permitted ranges raise `ValueError`.

Boolean values (`True` and `False`) are not accepted as integers.

Examples:

```python
throw_die(1)                   # ValueError
throw_die(6.5)                 # TypeError
throw_dice(0)                 # ValueError
throw_dice(2.5)               # TypeError
throw_die(6, "unknown")        # ValueError
throw_die(6, True)             # TypeError
```

**Note:** `gen_dice()` is a lazy generator. Its input validation takes place when iteration begins rather than when the generator is created.




