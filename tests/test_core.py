
from rust_result_pipeline.core import (
    Err, Ok, and_then, collect_results, map_err, map_result, parse_quantity,
    partition_results, run_pipeline, run_pipeline_steps, unwrap_or, unwrap_or_else, with_context)

def test_ok_is_ok(): assert Ok(1).is_ok() and not Ok(1).is_err()
def test_err_is_err(): assert Err("x").is_err() and not Err("x").is_ok()
def test_map_ok(): assert map_result(Ok(2), lambda x: x + 1) == Ok(3)
def test_map_err_passes_through(): assert map_result(Err("bad"), lambda x: x + 1) == Err("bad")
def test_map_err_transforms(): assert map_err(Err("bad"), str.upper) == Err("BAD")
def test_map_err_on_ok_unchanged(): assert map_err(Ok(5), str.upper) == Ok(5)
def test_and_then_ok(): assert and_then(Ok(2), lambda x: Ok(x * 10)) == Ok(20)
def test_and_then_err_short_circuits():
    calls = []
    r = and_then(Err("stop"), lambda x: calls.append(x) or Ok(x))
    assert r == Err("stop") and calls == []
def test_unwrap_or(): assert unwrap_or(Ok(7), 0) == 7 and unwrap_or(Err("e"), 0) == 0
def test_unwrap_or_else_uses_error(): assert unwrap_or_else(Err("e"), lambda e: len(e)) == 1
def test_with_context_prefixes(): assert with_context(Err("boom"), "ctx") == Err("ctx: boom")
def test_with_context_ok_unchanged(): assert with_context(Ok(1), "ctx") == Ok(1)
def test_collect_all_ok(): assert collect_results([Ok(1), Ok(2)]) == Ok([1, 2])
def test_collect_first_err_wins(): assert collect_results([Ok(1), Err("a"), Err("b")]) == Err("a")
def test_collect_empty(): assert collect_results([]) == Ok([])
def test_partition(): assert partition_results([Ok(1), Err("a"), Ok(2)]) == ([1, 2], ["a"])
def test_parse_quantity_ok(): assert parse_quantity(" 4 ") == Ok(4)
def test_parse_quantity_err(): assert parse_quantity("abc").is_err()
def test_pipeline_success(): assert run_pipeline("4") == Ok({"qty": 4, "total": 100})
def test_pipeline_stock_error_has_context():
    r = run_pipeline("99"); assert r.is_err() and "order pipeline" in r.error and "stock" in r.error
def test_pipeline_parse_error_has_context():
    r = run_pipeline("abc"); assert r.is_err() and "not a number" in r.error
def test_pipeline_short_circuits_later_steps():
    result, ran = run_pipeline_steps("abc")
    assert result.is_err() and ran == ["parse"]
def test_pipeline_stock_failure_skips_price():
    result, ran = run_pipeline_steps("99")
    assert result.is_err() and ran == ["parse", "positive", "stock"]
def test_pipeline_zero_rejected():
    assert run_pipeline("0").is_err()
