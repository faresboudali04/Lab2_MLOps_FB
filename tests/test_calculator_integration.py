from src.calculator import run


def make_io(inputs):
    inputs = iter(inputs)
    outputs = []

    def fake_input(prompt=""):
        outputs.append(prompt)
        return next(inputs)

    def fake_print(*args, **kwargs):
        outputs.append(" ".join(map(str, args)))

    return fake_input, fake_print, outputs


def test_add_flow():
    fake_in, fake_out, out = make_io(["1", "2", "3", "q"])
    run(inp=fake_in, out=fake_out)
    assert any("Result: 5.0" in line for line in out)


def test_divide_by_zero_is_handled():
    fake_in, fake_out, out = make_io(["4", "10", "0", "q"])
    run(inp=fake_in, out=fake_out)
    assert any("division by zero" in line.lower() for line in out)
