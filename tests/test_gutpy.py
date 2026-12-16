import pytest
from gutpy import *

def test_all():
    assert is_json_value({"a": [1, True, None, "x"]}) and not is_json_value(float("nan"))
    assert parse_json('{"k":1}') == {"k": 1} and try_parse_json("bad", {"ok": False}) == {"ok": False}
    assert '"a": 1' in stringify_json({"a": 1}, pretty=True)
    assert is_blank("   ") and not is_non_blank("") and is_email("dev@skipo.io")
    assert starts_with_any("https://x", ["http://", "https://"]) and ends_with_any("a.ts", [".ts"])
    assert capitalize("skipo") == "Skipo" and camel_case("hello_world-test") == "helloWorldTest"
    assert kebab_case("helloWorld") == "hello-world" and snake_case("helloWorld") == "hello_world"
    assert slugify("Hello World!") == "hello-world" and truncate("abcdef", 5) == "ab..."
    assert truncate_words("one two three", 2) == "one two..."
    assert compact([0, 1, None, "", False, "a"]) == [0, 1, "a"]
    assert unique([1, 2, 1, 3]) == [1, 2, 3] and chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert flatten([[1, 2], 3]) == [1, 2, 3] and last([1, 2, 3]) == 3
    assert has_own({"a": 1}, "a") and pick({"a": 1, "b": 2}, ["a"]) == {"a": 1}
    assert omit({"a": 1, "b": 2}, ["a"]) == {"b": 2} and is_plain_object({})
    assert is_finite_number(42) and not is_finite_number(True) and clamp(15, 0, 10) == 10
    assert in_range(5, 1, 10) and round_to(3.14159, 2) == 3.14 and total_sum([1, 2, 3.5]) == 6.5
    assert normalize_storage_path("/a/b/../c.txt") == "a/c.txt"
    assert encode_safe_path_segments("dir/my file.txt") == "dir/my%20file.txt"
    assert resolve_trusted_api_url("https://api.skipo.io", "/v1/ping", {"api.skipo.io"}) == "https://api.skipo.io/v1/ping"
    with pytest.raises(ValueError): resolve_trusted_api_url("https://evil.com", "/x", {"api.skipo.io"})
    assert is_url("https://skipo.io") and join_url("https://skipo.io/", "/api/", "v1") == "https://skipo.io/api/v1"
    assert get_query_param(set_query_param("https://skipo.io?a=1", "b", "2"), "b") == "2"
    v1, v2 = Semver.parse("1.2.3"), Semver.parse("v1.3.0")
    assert v1.compare(v2) < 0 and BackoffPolicy().delay_for_attempt(2) == 400
    assert generate_id("usr").startswith("usr_")
    assert define_api("echo", "core", "Echo", lambda p: p["x"]).handler({"x": 7}) == 7
    cache = SemanticInputCache(); assert cache.resolve("ns", "abc", lambda: 99) == 99
    reg = ModelRegistry(); reg.register("minilm", {"dims": 384}); assert reg.list_ids() == ["minilm"]
    st = MemoryStorage(); st.put("/docs/hi.txt", b"hi"); assert st.get("docs/hi.txt") == b"hi" and st.delete("docs/hi.txt")
    assert CapabilityContract("c1", "1.0.0", ("read",)).capability_id == "c1"
    assert InvocationContract("aiko", "c1").target_app == "aiko" and "[E1]" in str(GutError("E1", "boom"))
