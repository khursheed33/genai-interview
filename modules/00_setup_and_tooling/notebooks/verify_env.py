"""Manual smoke test for the learning environment."""

import platform
import sys


def main() -> None:
    print("Python:", sys.version)
    print("Platform:", platform.platform())
    print("Machine:", platform.machine())

    # NumPy
    import numpy as np

    print("NumPy:", np.__version__, "dot:", np.dot([1, 2], [3, 4]))

    # pandas
    import pandas as pd

    print("pandas:", pd.__version__)

    # scikit-learn
    from sklearn import __version__ as skl_version

    print("scikit-learn:", skl_version)

    # PyTorch + MPS
    import torch

    print("torch:", torch.__version__)
    print("MPS available:", torch.backends.mps.is_available())
    if torch.backends.mps.is_available():
        t = torch.ones(2, device="mps")
        print("MPS tensor sum:", float(t.sum().item()))

    print("\nSmoke test completed.")


if __name__ == "__main__":
    main()
