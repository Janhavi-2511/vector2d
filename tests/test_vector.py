from vector2d import Vector2D

def test_vector_addition():
    v1 = Vector2D(1, 2)
    v2 = Vector2D(3, 4)
    result = v1 + v2
    assert result == Vector2D(4, 6)

def test_vector_addition_with_negative_values():
    v1 = Vector2D(-1, -2)
    v2 = Vector2D(-3, -4)
    result = v1 + v2
    assert result == Vector2D(-4, -6)

def test_vector_length():
    v = Vector2D(3, 4)
    assert v.length() == 5.0    

def test_vector_length_with_zero_vector():
    v = Vector2D(0, 0)
    assert v.length() == 0.0

def test_vector_equality():
    v1 = Vector2D(1, 2)
    v2 = Vector2D(1, 2)
    v3 = Vector2D(2, 3)
    assert v1 == v2
    assert not (v1 == v3)

def test_vector_scalar_multiplication():
    v = Vector2D(2, 3)
    k = 4
    result = v * k
    assert result == Vector2D(8, 12)

def test_vector_scalar_multiplication_with_zero():
    v = Vector2D(5, 7)
    k = 0
    result = v * k
    assert result == Vector2D(0, 0)

def test_vector_scalar_multiplication_with_negative_scalar():
    v = Vector2D(2, 3)
    k = -2
    result = v * k
    assert result == Vector2D(-4, -6)   

def test_vector_repr():
    v = Vector2D(5, 6)
    assert repr(v) == "Vector2D(5, 6)"

def test_vector_repr_with_negative_values():
    v = Vector2D(-5, -6)
    assert repr(v) == "Vector2D(-5, -6)"

def test_vector_equality_with_non_vector():
    v = Vector2D(1, 2)
    assert v.__eq__("not a vector") == NotImplemented

def test_vector_equality_with_different_types():
    v = Vector2D(1, 2)
    assert v.__eq__(42) == NotImplemented

def test_vector_equality_with_same_instance():
    v = Vector2D(1, 2)
    assert v == v   

def test_inputs_dont_change_after_addition():
    v1 = Vector2D(1, 2)
    v2 = Vector2D(3, 4)
    result = v1 + v2
    assert v1 == Vector2D(1, 2)
    assert v2 == Vector2D(3, 4)

def test_vector_subtraction():
    v1 = Vector2D(1, 2)
    v2 = Vector2D(3, 4)
    result = v2 - v1
    assert result == Vector2D(2, 2)

def test_vector_subtraction_with_negative_values():
    v1 = Vector2D(-1, -2)
    v2 = Vector2D(-3, -4)
    result = v1 - v2
    assert result == Vector2D(2, 2)

def test_inputs_dont_change_after_subtraction():
    v1 = Vector2D(1, 2)
    v2 = Vector2D(3, 4)
    result = v2 - v1
    assert v1 == Vector2D(1, 2)
    assert v2 == Vector2D(3, 4)