A sharp covariance bound for the Gaussian DDVV quotient
An answer to the question of Ge, Li, Tang and Zhou
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build in this directory with Tectonic 0.17.0
    tectonic note.tex
Alternatively run pdflatex note.tex twice. References are embedded.

Theorem 1 assumes that the d Frobenius coordinate vectors across the m
samples are mutually independent N_m(0,K) vectors. It bounds the mean
quotient in terms of the rank of K. Corollary 2 specializes the bound to
independent equal-scale samples. Section 5 links the Lean declarations
for that specialization, the complex representation and the underlying
moment and basis identities. The extensions have written proofs.

Optional exact finite checks with the Python 3 standard library
    python3 verify.py

The first five columns are beta, n, real dimension d, ordered basis sum D
and D/d^2. Bilinearity and independent standard Gaussian coefficients
make the basis sum equal to the pair expectation in (4). For n=1,...,6
and beta=1,2,4 the script multiplies all pairs of sparse basis elements
using units 1,i,j,k. Dividing by the product of support sizes accounts
for the squared normalization factors. It also checks the subtraction
in (5) before integration, omitting the common factor t L(t). It uses
all nondecreasing positive eigenvalue lists of lengths 1 through 5
drawn from 1,2,3,4 and t in {0,1/3,1,4}, in exact rational arithmetic.
These checks cover finite instances of the two algebraic identities.
