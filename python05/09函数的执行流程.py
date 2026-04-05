def test_a():
    print("---a---")


def test_b():
    print("---b---")
    test_a()
    print("---c---")

print(test_b())