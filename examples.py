from rython import (
    Debug,
    Default,
    Err,
    From,
    Nothing,
    Result,
    RyIterator,
    Some,
    derive,
    impl,
)


# --- Monads ---
def test_monads():
    print("Testing Monads...")
    x = Some(10)
    y = x.map(lambda v: v * 2).unwrap()
    assert y == 20

    match x:
        case Some(v):
            print(f"Matched Some({v})")
        case _:
            print("Matched Nothing")

    err: Result[int, str] = Err("Something failed")
    assert err.is_err()
    print("Monads Passed.")


# --- Default ---
@derive(Default, Debug)
class Config:
    host: str = "localhost"
    port: int = 8080


@impl(Default, for_type=int)
class IntDefault:
    def default(self) -> int:
        return 0


def test_default():
    print("Testing Default...")
    c = Default(Config).default()
    assert c.host == "localhost"
    assert c.port == 8080
    print(f"Default Config: {Debug(c).fmt()}")

    # Test int default
    i = Default(int).default()
    assert i == 0
    print("Default Passed.")


# --- Iterators ---
def test_iterators():
    print("Testing Iterators...")
    data = [1, 2, 3, 4, 5]
    result = RyIterator(data).filter(lambda x: x % 2 != 0).map(lambda x: x * 10).collect(list)

    assert result == [10, 30, 50]
    print(f"Iterator result: {result}")

    # Test next() -> Option
    it = RyIterator([1])
    assert it.next() == Some(1)
    assert it.next() == Nothing
    print("Iterators Passed.")


def test_from():
    # from rython import From
    @impl(From, for_type=int)
    class IntFromStr:
        def from_(self, s: str) -> int:
            return int(s)

    # Usage: From(int).from_("123")
    val = From(int).from_("123")
    assert val == 123
    print("From Trait Passed.")


if __name__ == "__main__":
    test_monads()
    test_iterators()
    test_default()
    test_from()
