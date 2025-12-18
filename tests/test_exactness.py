"""
Tests for the Exactness enum exposed to Python.
"""

from pydantic_core import Exactness


class TestExactnessEnum:
    """Tests for basic Exactness enum functionality."""

    def test_exactness_values_exist(self):
        """Test that all expected Exactness values are accessible."""
        assert hasattr(Exactness, 'lax')
        assert hasattr(Exactness, 'strict')
        assert hasattr(Exactness, 'exact')

    def test_exactness_repr(self):
        """Test the repr of Exactness values."""
        assert repr(Exactness.lax) == 'Exactness.lax'
        assert repr(Exactness.strict) == 'Exactness.strict'
        assert repr(Exactness.exact) == 'Exactness.exact'

    def test_exactness_str(self):
        """Test the str of Exactness values."""
        assert str(Exactness.lax) == 'lax'
        assert str(Exactness.strict) == 'strict'
        assert str(Exactness.exact) == 'exact'


class TestExactnessOrdering:
    """Tests for Exactness ordering (lax < strict < exact)."""

    def test_ordering_less_than(self):
        """Test < comparisons."""
        assert Exactness.lax < Exactness.strict
        assert Exactness.strict < Exactness.exact
        assert Exactness.lax < Exactness.exact

    def test_ordering_less_than_or_equal(self):
        """Test <= comparisons."""
        assert Exactness.lax <= Exactness.lax
        assert Exactness.lax <= Exactness.strict
        assert Exactness.lax <= Exactness.exact
        assert Exactness.strict <= Exactness.strict
        assert Exactness.strict <= Exactness.exact
        assert Exactness.exact <= Exactness.exact

    def test_ordering_greater_than(self):
        """Test > comparisons."""
        assert Exactness.exact > Exactness.strict
        assert Exactness.strict > Exactness.lax
        assert Exactness.exact > Exactness.lax

    def test_ordering_greater_than_or_equal(self):
        """Test >= comparisons."""
        assert Exactness.exact >= Exactness.exact
        assert Exactness.exact >= Exactness.strict
        assert Exactness.exact >= Exactness.lax
        assert Exactness.strict >= Exactness.strict
        assert Exactness.strict >= Exactness.lax
        assert Exactness.lax >= Exactness.lax

    def test_sorting(self):
        """Test that Exactness values can be sorted."""
        values = [Exactness.exact, Exactness.lax, Exactness.strict]
        sorted_values = sorted(values)
        assert sorted_values == [Exactness.lax, Exactness.strict, Exactness.exact]

    def test_min_max(self):
        """Test min/max on Exactness values."""
        values = [Exactness.exact, Exactness.lax, Exactness.strict]
        assert min(values) == Exactness.lax
        assert max(values) == Exactness.exact


class TestExactnessEquality:
    """Tests for Exactness equality and hashing."""

    def test_equality(self):
        """Test equality comparisons."""
        assert Exactness.lax == Exactness.lax
        assert Exactness.strict == Exactness.strict
        assert Exactness.exact == Exactness.exact
        assert not (Exactness.lax == Exactness.strict)
        assert not (Exactness.strict == Exactness.exact)

    def test_inequality(self):
        """Test inequality comparisons."""
        assert Exactness.lax != Exactness.strict
        assert Exactness.strict != Exactness.exact
        assert Exactness.lax != Exactness.exact
        assert not (Exactness.lax != Exactness.lax)

    def test_hash(self):
        """Test that Exactness values are hashable."""
        # Should not raise
        hash(Exactness.lax)
        hash(Exactness.strict)
        hash(Exactness.exact)

        # Different values should have different hashes (usually)
        hashes = {hash(Exactness.lax), hash(Exactness.strict), hash(Exactness.exact)}
        assert len(hashes) == 3

    def test_use_in_set(self):
        """Test that Exactness values can be used in sets."""
        s = {Exactness.lax, Exactness.strict, Exactness.exact}
        assert len(s) == 3
        assert Exactness.lax in s
        assert Exactness.strict in s
        assert Exactness.exact in s

    def test_use_as_dict_key(self):
        """Test that Exactness values can be used as dict keys."""
        d = {
            Exactness.lax: 'lax_value',
            Exactness.strict: 'strict_value',
            Exactness.exact: 'exact_value',
        }
        assert d[Exactness.lax] == 'lax_value'
        assert d[Exactness.strict] == 'strict_value'
        assert d[Exactness.exact] == 'exact_value'


class TestExactnessIntComparison:
    """Tests for Exactness int comparison (eq_int)."""

    def test_int_values(self):
        """Test that Exactness values can be compared to their int equivalents."""
        assert Exactness.lax == 0
        assert Exactness.strict == 1
        assert Exactness.exact == 2

    def test_int_inequality(self):
        """Test inequality with int values."""
        assert Exactness.lax != 1
        assert Exactness.lax != 2
        assert Exactness.strict != 0
        assert Exactness.strict != 2
        assert Exactness.exact != 0
        assert Exactness.exact != 1
