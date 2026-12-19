# Courant-sharp eigenvalues on square flat tori

Keep the files together and run the following command from this directory.

```
python -B verify.py
```

Tested with Python 3.14.2 and the standard library alone. Keep assertions enabled. A failed comparison raises an exception and a successful run exits with status zero.

The script starts from the constant coefficient and forms the square counts through degree 26, extending to degree 32 in dimension five. It checks the four- and six-square divisor formulas against these counts at every positive degree. For energies 2 through 27 it prints the cases where the alternating sum fails to exceed one, together with their first indices, for dimensions two through six. Dimensions two and three are comparisons with the known cases.

In dimension four the exceptional pair is (17, 1282). The list is empty in five and six. Beyond that interval the separate calculation S_5(33) = -9 shows why dimension five cannot start the induction. The subsequent nineteen integers are the six-square alternating sums at energies 2 through 20. The final rational values check the Bessel series. The script also checks the cutoff inequalities by exact fractions. The proof of the infinite six-square inequality is in Section 3.
