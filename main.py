import pydisks
import sympy as sp
from pydisks import revolve, x, y, RevolutionError

def print_banner():
    print("=" * 60)
    print("📐  CALCULUS SOLIDS OF REVOLUTION HOMEWORK CHECKER  📐")
    print("=" * 60)
    print("Supported methods: Disc, Washer, and Shell via SymPy.")
    print("Enter expressions using Python math syntax (e.g., x**2, sp.sqrt(x)).")
    print("-" * 60)

def main():
    print_banner()
    
    # 1. Get the primary curve
    func_str = input("Enter your main curve f(x) or f(y) [e.g., x**2]: ").strip()
    try:
        # Safely parse the expression using SymPy's parser with local variables
        curve = sp.sympify(func_str, locals={'x': x, 'y': y, 'sp': sp})
    except Exception as e:
        print(f"❌ Invalid math expression: {e}")
        return

    # 2. Get an optional inner curve for Washer method
    inner_str = input("Enter inner curve (Press Enter if none / Disc / Shell): ").strip()
    inner_curve = None
    if inner_str:
        try:
            inner_curve = sp.sympify(inner_str, locals={'x': x, 'y': y, 'sp': sp})
        except Exception as e:
            print(f"❌ Invalid inner curve expression: {e}")
            return

    # 3. Get bounds
    try:
        lower_bound = float(input("Enter lower bound (a): "))
        upper_bound = float(input("Enter upper bound (b): "))
    except ValueError:
        print("❌ Bounds must be numeric values.")
        return

    # 4. Get rotation axis
    print("\nAxis formats examples: 'x' (x-axis), 'y' (y-axis), 'x=2', 'y=-1'")
    axis = input("Enter axis of rotation [default 'x']: ").strip() or "x"

    # 5. Compute using pydisks dispatcher
    print("\nEvaluating solid configuration...")
    try:
        # revolve automatically picks between disc and washer, checks domains and self-intersections
        result = revolve(curve, lower_bound, upper_bound, axis=axis, inner=inner_curve)
        
        print("\n✅ CALCULATED SUCCESSFULLY!")
        print(f"• Method Used:  {result['method'].upper()}")
        print(f"• Exact Volume: {result['volume']}")
        print(f"• Approx Float: {result['approx']:.4f}")
        
    except RevolutionError as re:
        # Handles specific math mistakes outlined in pydisks docs
        print(f"\n❌ Math/Setup Error: {re}")
    except Exception as e:
        print(f"\n❌ An unexpected execution error occurred: {e}")

if __name__ == "__main__":
    while True:
        main()
        print("\n" + "="*60)
        choice = input("Check another problem? (y/n): ").lower().strip()
        if choice != 'y':
            print("Good luck with your calculus studies! Bye!")
            break
        print("\n\n")
