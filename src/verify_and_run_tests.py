
import sys, pytest, collections, collections.abc, urllib3.exceptions, _pytest.pytester, numpy;
collections.Mapping = collections.abc.Mapping;
collections.MutableMapping = collections.abc.MutableMapping;
collections.MutableSet = collections.abc.MutableSet;
collections.Sequence = collections.abc.Sequence;
collections.Callable = collections.abc.Callable;
collections.Iterable = collections.abc.Iterable;
collections.Iterator = collections.abc.Iterator;
urllib3.exceptions.SNIMissingWarning = urllib3.exceptions.DependencyWarning;
pytest.RemovedInPytest4Warning = DeprecationWarning;
_pytest.pytester.Testdir = _pytest.pytester.Pytester;
numpy.PINF = numpy.inf;
numpy.unicode_ = numpy.str_;
numpy.bytes_ = numpy.bytes_;
numpy.float_ = numpy.float64;
numpy.string_ = numpy.bytes_;
numpy.NaN = numpy.nan;


import sys
import subprocess
import os

# Verify the current Python executable
print(f'Python executable: {sys.executable}')
print(f'Current working directory: {os.getcwd()}')

# Check if near-api-py is already installed
try:
    import near_api_py
    print('near-api-py is already installed')
except ImportError:
    print('near-api-py is not installed, attempting to install...')
    # Install required dependencies
    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'near-api-py'])
    # Verify installation
    try:
        import near_api_py
        print('near-api-py installed successfully')
    except ImportError as e:
        print(f'Failed to import near-api-py: {e}')

# Run tests
try:
    import pytest
    print('pytest is installed')
    # Run the tests
    subprocess.check_call([sys.executable, '-m', 'pytest', '-v'])
except ImportError as e:
    print(f'pytest is not installed: {e}')