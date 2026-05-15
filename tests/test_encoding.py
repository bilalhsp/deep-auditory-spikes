import unittest

import numpy as np

try:
    from auditory_cortex.encoding import LinearModel
except Exception as exc:  # pragma: no cover - optional GPU deps may be absent.
    LinearModel = None
    IMPORT_ERROR = exc
else:
    IMPORT_ERROR = None


@unittest.skipIf(LinearModel is None, f"encoding dependencies unavailable: {IMPORT_ERROR}")
class LinearModelTests(unittest.TestCase):
    def test_vector_lambdas_match_separate_scalar_fits(self):
        rng = np.random.default_rng(0)
        X = rng.normal(size=(64, 8))
        y = rng.normal(size=(64, 5))
        lambdas = np.array([1e-3, 1e0, 1e2, 1e0, 1e-3])

        vector_beta = LinearModel(alpha=lambdas).reg(X, y, lmbda=lambdas)
        scalar_beta = np.column_stack(
            [
                LinearModel(alpha=lmbda).reg(X, y[:, target], lmbda=lmbda)
                for target, lmbda in enumerate(lambdas)
            ]
        )

        np.testing.assert_allclose(vector_beta, scalar_beta, rtol=1e-10, atol=1e-10)


if __name__ == "__main__":
    unittest.main()
