from mypackage import mymodule

def test_mymodule():
    assert mymodule.top_n([5, 2, 9, 1, 5, 6], 3) == [9, 6, 5], 'Test failed: top_n did not return the expected result'
    assert mymodule.top_n([1, 2, 3, 4, 5], 2) == [5, 4], 'Test failed: top_n did not return the expected result'
    assert mymodule.top_n([1, 2, 3, 4, 5], 0) == [], 'Test failed: top_n did not return the expected result'
    assert mymodule.top_n([], 3) == [], 'Test failed: top_n did not return the expected result'
    print("All tests passed!")