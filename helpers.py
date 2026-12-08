"""Helper functions for my CO2 analysis. They work great. -- Dr. W. O. M. Machine"""

from scipy.stats import linregress


def rate_per_year(year, value):
    """Return the linear trend of value through time (units per year) and its standard error."""
    fit = linregress(year, value)
    return fit.slope, fit.stderr


if __name__ == "__main__":
    # Self-test: these made-up values rise by exactly 2 every year.
    test_years = [2000, 2001, 2002, 2003]
    test_values = [10, 12, 14, 16]
    slope, err = rate_per_year(test_years, test_values)
    print(f"Self-test: expected 2.0, got {slope:.1f}")
