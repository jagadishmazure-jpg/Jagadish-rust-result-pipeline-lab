
"""Offline Python simulation of Rust Result<T, E>, map/and_then and the ? operator.

This is not compiled Rust. Ok/Err are values; a pipeline short-circuits on the
first Err exactly as ? returns early from a Rust function. Fictional, offline.
"""
from dataclasses import dataclass
from typing import Callable, Generic, List, TypeVar, Union

T = TypeVar("T"); U = TypeVar("U"); E = TypeVar("E")

@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T
    def is_ok(self): return True
    def is_err(self): return False

@dataclass(frozen=True)
class Err(Generic[E]):
    error: E
    def is_ok(self): return False
    def is_err(self): return True

Result = Union[Ok, Err]

def map_result(result, fn):
    """Transform the Ok value; an Err passes through untouched."""
    return Ok(fn(result.value)) if isinstance(result, Ok) else result

def map_err(result, fn):
    return Err(fn(result.error)) if isinstance(result, Err) else result

def and_then(result, fn):
    """Chain a step that itself can fail; Err short-circuits (the ? behaviour)."""
    return fn(result.value) if isinstance(result, Ok) else result

def unwrap_or(result, default):
    return result.value if isinstance(result, Ok) else default

def unwrap_or_else(result, fn):
    return result.value if isinstance(result, Ok) else fn(result.error)

def with_context(result, context):
    """Add error context, like anyhow Context / thiserror #[from] wrapping."""
    return map_err(result, lambda e: f"{context}: {e}")

def collect_results(results):
    """Vec<Result<T,E>> -> Result<Vec<T>,E>: first Err wins, like collect in Rust."""
    values = []
    for r in results:
        if isinstance(r, Err):
            return r
        values.append(r.value)
    return Ok(values)

def partition_results(results):
    oks = [r.value for r in results if isinstance(r, Ok)]
    errs = [r.error for r in results if isinstance(r, Err)]
    return oks, errs

# --- A fictional NorthHarvest order pipeline: each step can fail ---
def parse_quantity(text):
    text = str(text).strip()
    return Ok(int(text)) if text.isdigit() else Err(f"not a number: {text!r}")

def check_positive(qty):
    return Ok(qty) if qty > 0 else Err(f"quantity must be positive, got {qty}")

def check_stock(qty, stock=10):
    return Ok(qty) if qty <= stock else Err(f"only {stock} in stock, asked {qty}")

def price_order(qty, unit_price=25):
    return Ok({"qty": qty, "total": qty * unit_price})

def run_pipeline(raw, stock=10):
    """?-style chain: the first Err returns immediately, later steps never run."""
    result = parse_quantity(raw)
    result = and_then(result, check_positive)
    result = and_then(result, lambda q: check_stock(q, stock))
    result = and_then(result, price_order)
    return with_context(result, "order pipeline")

def run_pipeline_steps(raw, stock=10):
    """Same pipeline, recording which steps actually ran (proves short-circuit)."""
    ran = []
    def step(name, fn):
        def wrapped(value):
            ran.append(name)
            return fn(value)
        return wrapped
    result = parse_quantity(raw); ran.append("parse")
    result = and_then(result, step("positive", check_positive))
    result = and_then(result, step("stock", lambda q: check_stock(q, stock)))
    result = and_then(result, step("price", price_order))
    return result, ran
