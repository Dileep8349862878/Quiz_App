import streamlit as st

# Title
st.title("📝 Simple Quiz App")

quiz = {
    "Identify the conic section: 9x^2 + 18x + 9y^2 - 15y - 10 = 0": ["Circle", "Ellipse", "Parabola", "Hyperbola", "Circle"],
    "Identify the conic section: 9x^2 + 18x - 9y^2 - 15y - 10 = 0": ["Circle", "Ellipse", "Parabola", "Hyperbola", "Hyperbola"],
    "Identify the conic section: 9x^2 + 18x - 15y - 10 = 0": ["Circle", "Ellipse", "Parabola", "Hyperbola", "Parabola"],
    "Identify the conic section: 9x^2 + 18x + 5y^2 - 15y - 10 = 0": ["Circle", "Ellipse", "Parabola", "Hyperbola", "Ellipse"],
    "Find the standard form of the circle with center (-2,1) through point (-3,3)": ["(x+2)^2+(y-1)^2=5", "(x-2)^2+(y+1)^2=5", "(x+2)^2+(y+1)^2=5", "(x-2)^2+(y-1)^2=5", "(x+2)^2+(y-1)^2=5"],
    "Parabola with focus (-8,2) and directrix y=4": ["(x+8)^2=4(y-3)", "(x+8)^2=-4(y-3)", "(x-8)^2=4(y+3)", "(x-8)^2=-4(y+3)", "(x+8)^2=-4(y-3)"],
    "Ellipse with vertices (10,-6), (-4,-6) and minor axis length 6": ["(x-3)^2/49+(y+6)^2/9=1", "(x+3)^2/49+(y-6)^2/9=1", "(x-3)^2/9+(y+6)^2/49=1", "(x+3)^2/9+(y-6)^2/49=1", "(x-3)^2/49+(y+6)^2/9=1"],
    "Hyperbola with vertices (3,0), (-3,0) and foci (7,0), (-7,0)": ["x^2/9 - y^2/40 = 1", "y^2/9 - x^2/40 = 1", "x^2/40 - y^2/9 = 1", "y^2/40 - x^2/9 = 1", "x^2/9 - y^2/40 = 1"],
    "Identify & convert: 9x^2 - y^2 -72x + 8y +119=0": ["Circle", "Parabola", "Hyperbola", "Ellipse", "Hyperbola"],
    "Identify & convert: x^2 + y^2 + 4x + 6y - 3=0": ["Circle", "Parabola", "Hyperbola", "Ellipse", "Circle"],
    "Identify & convert: x^2 - 8x - 4y + 20=0": ["Circle", "Parabola", "Hyperbola", "Ellipse", "Parabola"],
    "Identify & convert: 3x^2 + 8y^2 +12x -112y +380=0": ["Circle", "Parabola", "Hyperbola", "Ellipse", "Ellipse"],
    "Identify & graph: (x+2)^2/4 - (y+1)^2/25 = 1": ["Circle", "Parabola", "Ellipse", "Hyperbola", "Hyperbola"],
    "Identify & graph: (x+2)^2/9 + (y-3)^2/16 = 1": ["Circle", "Parabola", "Ellipse", "Hyperbola", "Ellipse"],
    "Identify & graph: (x-3)^2 + (y-1)^2 = 9": ["Circle", "Parabola", "Ellipse", "Hyperbola", "Circle"],
    "Identify & graph: -16(y+3) = (x-2)^2": ["Circle", "Parabola", "Ellipse", "Hyperbola", "Parabola"],
    "Polar coordinates of (-4,2)": ["(r≈4.47, θ≈2.67)", "(r≈4.47, θ≈0.5)", "(r≈2, θ≈2.67)", "(r≈5, θ≈3)", "(r≈4.47, θ≈2.67)"],
    "Rectangular coordinates of (2, π)": ["(-2,0)", "(2,0)", "(0,2)", "(-2,2)", "(-2,0)"],
    "Identify the curve: r = 4 + 2sinθ": ["Rose", "Cardioid", "Limaçon", "Lemniscate", "Limaçon"],
    "Identify the curve: r = 5sin(4θ)": ["Rose", "Circle", "Limaçon", "Parabola", "Rose"],
}


# Score counter
score = 0
answers = {}

st.subheader("Answer the questions below:")

for i, (q, options) in enumerate(quiz.items(), 1):
    user_ans = st.radio(f"{i}. {q}", options[:-1], key=q)
    answers[q] = user_ans
    if user_ans == options[-1]:
        score += 1

if st.button("Submit"):
    st.success(f"🎉 You got {score}/{len(quiz)} correct!")
    st.write("Your Answers:")
    for q, ans in answers.items():
        st.write(f"- **{q}**: {ans} ✅" if ans == quiz[q][-1] else f"- **{q}**: {ans} ❌ (Correct: {quiz[q][-1]})")
