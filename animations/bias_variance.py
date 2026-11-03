
from manim import *
import numpy as np


# ============================================================
# Bias–Variance Tradeoff
# Manim Community Edition v0.22.1
#
# Run:
# manim -pqh bias_var.py BiasVarianceTradeoff
# ============================================================


class BiasVarianceTradeoff(Scene):

    # --------------------------------------------------------
    # General slide helpers
    # --------------------------------------------------------

    def clear_scene(self):
        self.play(*[FadeOut(mob) for mob in self.mobjects])

    def heading(self, section, title):
        section_text = Text(
            section,
            font_size=22,
            color=BLUE_C
        ).to_edge(UP)

        title_text = Text(
            title,
            font_size=34,
            weight=BOLD
        ).next_to(section_text, DOWN, buff=0.2)

        self.play(
            FadeIn(section_text),
            Write(title_text)
        )

        return VGroup(section_text, title_text)

    def explanation(self, text, position=DOWN, color=WHITE, size=25):
        obj = Text(
            text,
            font_size=size,
            color=color,
            line_spacing=0.8
        )

        obj.move_to(position)
        self.play(FadeIn(obj))

        return obj

    def equation(self, latex, scale=0.9, position=ORIGIN, color=YELLOW):
        eq = MathTex(
            latex,
            color=color
        ).scale(scale).move_to(position)

        self.play(Write(eq))
        return eq

    def pause(self, duration=2):
        self.wait(duration)

    def next_slide(self, *objects):
        self.play(*[FadeOut(obj) for obj in objects])
        self.wait(0.3)

    # --------------------------------------------------------
    # Main animation
    # --------------------------------------------------------

    def construct(self):

        # ====================================================
        # INTRODUCTION
        # ====================================================

        title = Text(
            "The Bias–Variance Tradeoff",
            font_size=46,
            weight=BOLD
        )

        subtitle = Text(
            "Understanding the mathematics behind prediction error",
            font_size=23,
            color=GRAY_B
        ).next_to(title, DOWN, buff=0.35)

        self.play(Write(title))
        self.play(FadeIn(subtitle))
        self.wait(3)
        self.clear_scene()

        # ====================================================
        # SECTION 1: TRAINING DATA
        # ====================================================

        header = self.heading(
            "SECTION 1",
            "Where does the training data come from?"
        )

        eq1 = self.equation(
            r"D = \{(x_1,y_1), (x_2,y_2), \ldots, (x_n,y_n)\}",
            scale=0.9,
            position=UP * 0.5
        )

        desc1 = self.explanation(
            "Our dataset contains n input–output pairs.",
            position=DOWN * 1.2
        )

        self.wait(2)

        self.play(FadeOut(desc1))

        eq2 = self.equation(
            r"(x_i,y_i) \overset{i.i.d.}{\sim} P(X,Y)",
            scale=0.9,
            position=DOWN * 0.5
        )

        desc2 = self.explanation(
            "Each sample is independently drawn from the same data distribution.",
            position=DOWN * 2
        )

        self.wait(3)
        self.clear_scene()

        # ====================================================
        # SECTION 2: EXPECTED LABEL
        # ====================================================

        header = self.heading(
            "SECTION 2",
            "Why can one input have multiple labels?"
        )

        example = Text(
            "Imagine two houses with identical features\n"
            "but different selling prices.",
            font_size=27,
            line_spacing=1
        ).move_to(UP * 0.8)

        self.play(FadeIn(example))

        eq3 = self.equation(
            r"\mathbf{x} = \text{house features}, \qquad y = \text{house price}",
            scale=0.65,
            position=DOWN * 0.5
        )

        self.wait(3)
        self.clear_scene()

        header = self.heading(
            "SECTION 2",
            "Expected label given an input"
        )

        eq4 = self.equation(
            r"\bar{y}(\mathbf{x}) = "
            r"\mathbb{E}_{y \mid \mathbf{x}}[Y]",
            scale=0.95,
            position=UP * 0.7
        )

        desc = self.explanation(
            "This is the average label expected for a given input x.",
            position=DOWN * 0.8
        )

        self.wait(2)

        self.play(FadeOut(desc))

        eq5 = self.equation(
            r"\bar{y}(\mathbf{x}) = "
            r"\int_y y \, P(y \mid \mathbf{x}) \, dy",
            scale=0.85,
            position=DOWN * 0.6
        )

        desc = self.explanation(
            "We average all possible labels, weighted by their conditional probability.",
            position=DOWN * 2
        )

        self.wait(3)
        self.clear_scene()

        # ====================================================
        # SECTION 3: LEARNING ALGORITHM
        # ====================================================

        header = self.heading(
            "SECTION 3",
            "How does a learning algorithm produce a model?"
        )

        algorithm = MathTex(
            r"\mathcal{A}",
            color=BLUE_C
        ).scale(1.4).move_to(LEFT * 3)

        dataset = MathTex(
            r"D",
            color=YELLOW
        ).scale(1.4).move_to(LEFT * 3 + DOWN * 1.2)

        arrow = Arrow(
            LEFT * 1.8,
            RIGHT * 0.2,
            buff=0.1
        )

        model = MathTex(
            r"h_D",
            color=GREEN
        ).scale(1.5).move_to(RIGHT * 2)

        self.play(
            FadeIn(algorithm),
            FadeIn(dataset)
        )

        self.play(GrowArrow(arrow))
        self.play(FadeIn(model))

        self.explanation(
            "The algorithm takes a training dataset and learns a hypothesis.",
            position=DOWN * 2
        )

        self.wait(3)
        self.clear_scene()

        header = self.heading(
            "SECTION 3",
            "The learned hypothesis"
        )

        eq6 = self.equation(
            r"h_D = \mathcal{A}(D)",
            scale=1.2,
            position=UP * 0.5
        )

        desc = self.explanation(
            "The learned model depends on the particular dataset D.",
            position=DOWN * 0.7
        )

        self.wait(2)

        self.play(FadeOut(desc))

        desc2 = self.explanation(
            "A different training dataset can produce a different model.",
            position=DOWN * 1.3,
            color=YELLOW
        )

        self.wait(3)
        self.clear_scene()

        # ====================================================
        # SECTION 3A: EXPECTED TEST ERROR FOR ONE MODEL
        # ====================================================

        header = self.heading(
            "SECTION 3A",
            "Expected test error for a trained model"
        )

        eq7 = self.equation(
            r"\mathbb{E}_{(\mathbf{x},y)\sim P}"
            r"\left[(h_D(\mathbf{x})-y)^2\right]",
            scale=0.8,
            position=UP * 0.7
        )

        desc = self.explanation(
            "We evaluate the model on new test samples drawn from P.",
            position=DOWN * 0.7
        )

        self.wait(3)
        self.play(FadeOut(desc))

        eq8 = self.equation(
            r"\int_{\mathbf{x}}\int_y"
            r"(h_D(\mathbf{x})-y)^2"
            r"P(\mathbf{x},y)\,dy\,d\mathbf{x}",
            scale=0.65,
            position=DOWN * 0.5
        )

        desc = self.explanation(
            "The expectation averages squared prediction error over the test distribution.",
            position=DOWN * 2
        )

        self.wait(3)
        self.clear_scene()

        # ====================================================
        # SECTION 3B: EXPECTED CLASSIFIER
        # ====================================================

        header = self.heading(
            "SECTION 3B",
            "But the training dataset is also random!"
        )

        eq9 = self.equation(
            r"D \sim P^n",
            scale=1.2,
            position=UP * 0.8
        )

        desc = self.explanation(
            "The training dataset itself is sampled from the data distribution.",
            position=DOWN * 0.3
        )

        self.wait(2)
        self.play(FadeOut(desc))

        eq10 = self.equation(
            r"h_D = \mathcal{A}(D)",
            scale=1.0,
            position=DOWN * 0.5
        )

        desc = self.explanation(
            "Therefore, the learned hypothesis is also a random variable.",
            position=DOWN * 1.7,
            color=YELLOW
        )

        self.wait(3)
        self.clear_scene()

        header = self.heading(
            "SECTION 3B",
            "Expected classifier"
        )

        eq11 = self.equation(
            r"\bar{h} = "
            r"\mathbb{E}_{D\sim P^n}[h_D]",
            scale=1.0,
            position=UP * 0.8
        )

        desc = self.explanation(
            "Imagine training the algorithm on many possible datasets.",
            position=DOWN * 0.3
        )

        self.wait(2)
        self.play(FadeOut(desc))

        eq12 = self.equation(
            r"\bar{h} = \int_D h_D P(D)\,dD",
            scale=0.85,
            position=DOWN * 0.5
        )

        desc = self.explanation(
            "The expected classifier is the probability-weighted average of learned models.",
            position=DOWN * 1.8
        )

        self.wait(3)
        self.clear_scene()

        # ====================================================
        # SECTION 3C: EXPECTATION OVER TEST DATA AND TRAINING
        # ====================================================

        header = self.heading(
            "SECTION 3C",
            "Expected test error of the learning algorithm"
        )

        eq13 = self.equation(
            r"\mathbb{E}_{\substack{(\mathbf{x},y)\sim P\\D\sim P^n}}"
            r"\left[(h_D(\mathbf{x})-y)^2\right]",
            scale=0.75,
            position=UP * 0.6
        )

        desc = self.explanation(
            "Now we average over two sources of randomness.",
            position=DOWN * 0.2
        )

        self.wait(2)

        self.play(FadeOut(desc))

        train = MathTex(
            r"D \sim P^n",
            color=YELLOW
        ).scale(0.9).move_to(LEFT * 3 + DOWN * 1.1)

        test = MathTex(
            r"(\mathbf{x},y)\sim P",
            color=GREEN
        ).scale(0.9).move_to(RIGHT * 2.5 + DOWN * 1.1)

        self.play(FadeIn(train), FadeIn(test))

        desc = self.explanation(
            "D represents training samples; (x,y) represents an independent test sample.",
            position=DOWN * 2
        )

        self.wait(3)
        self.clear_scene()

        # ====================================================
        # SECTION 4: DECOMPOSITION OF EXPECTED TEST ERROR
        # ====================================================

        header = self.heading(
            "SECTION 4",
            "Decomposing expected test error"
        )

        eq14 = self.equation(
            r"h_D(\mathbf{x})-y = "
            r"[h_D(\mathbf{x})-\bar{h}(\mathbf{x})]"
            r"+[\bar{h}(\mathbf{x})-y]",
            scale=0.68,
            position=UP * 0.7
        )

        desc = self.explanation(
            "Add and subtract the expected classifier. The value does not change.",
            position=DOWN * 0.8
        )

        self.wait(3)
        self.clear_scene()

        header = self.heading(
            "SECTION 4",
            "Expand the squared error"
        )

        eq15 = self.equation(
            r"(a+b)^2 = a^2 + 2ab + b^2",
            scale=1.0,
            position=UP * 0.9
        )

        eq16 = self.equation(
            r"a=h_D(\mathbf{x})-\bar{h}(\mathbf{x})",
            scale=0.7,
            position=ORIGIN
        )

        eq17 = self.equation(
            r"b=\bar{h}(\mathbf{x})-y",
            scale=0.7,
            position=DOWN * 0.8
        )

        self.wait(3)
        self.clear_scene()

        header = self.heading(
            "SECTION 4",
            "The expanded expected error"
        )

        eq18 = MathTex(
            r"\mathbb{E}_{\mathbf{x},y,D}"
            r"[(h_D(\mathbf{x})-y)^2]"
            r"\\[5pt]"
            r"="
            r"\mathbb{E}_{\mathbf{x},D}"
            r"[(h_D(\mathbf{x})-\bar{h}(\mathbf{x}))^2]"
            r"\\[5pt]"
            r"+2\mathbb{E}_{\mathbf{x},y,D}"
            r"[(h_D(\mathbf{x})-\bar{h}(\mathbf{x}))"
            r"(\bar{h}(\mathbf{x})-y)]"
            r"\\[5pt]"
            r"+\mathbb{E}_{\mathbf{x},y}"
            r"[(\bar{h}(\mathbf{x})-y)^2]"
        ).scale(0.55).move_to(ORIGIN)

        self.play(Write(eq18))
        self.wait(4)
        self.clear_scene()

        # ====================================================
        # SECTION 5: WHY THE FIRST CROSS TERM IS ZERO
        # ====================================================

        header = self.heading(
            "SECTION 5",
            "Why does the first cross-term vanish?"
        )

        eq19 = MathTex(
            r"\mathbb{E}_{D}"
            r"[h_D(\mathbf{x})-\bar{h}(\mathbf{x})]"
            r"\\[8pt]"
            r"="
            r"\mathbb{E}_{D}[h_D(\mathbf{x})]"
            r"-\bar{h}(\mathbf{x})"
            r"\\[8pt]"
            r"="
            r"\bar{h}(\mathbf{x})-\bar{h}(\mathbf{x})"
            r"=0"
        ).scale(0.75).move_to(UP * 0.3)

        self.play(Write(eq19))

        desc = self.explanation(
            "By definition, the expected prediction equals the average learned prediction.",
            position=DOWN * 1.5
        )

        self.wait(4)
        self.clear_scene()

        header = self.heading(
            "SECTION 5",
            "The remaining error terms"
        )

        eq20 = self.equation(
            r"\text{Expected Test Error}"
            r"=\text{Variance}"
            r"+\mathbb{E}_{\mathbf{x},y}"
            r"[(\bar{h}(\mathbf{x})-y)^2]",
            scale=0.65,
            position=UP * 0.6
        )

        desc = self.explanation(
            "The first term measures variation across training datasets.",
            position=DOWN * 0.4
        )

        self.wait(3)
        self.clear_scene()

        # ====================================================
        # SECTION 6: DECOMPOSING THE REMAINING TERM
        # ====================================================

        header = self.heading(
            "SECTION 6",
            "Separate model error from data noise"
        )

        eq21 = self.equation(
            r"\bar{h}(\mathbf{x})-y"
            r"="
            r"[\bar{h}(\mathbf{x})-\bar{y}(\mathbf{x})]"
            r"+[\bar{y}(\mathbf{x})-y]",
            scale=0.67,
            position=UP * 0.6
        )

        desc = self.explanation(
            "Add and subtract the expected label.",
            position=DOWN * 0.5
        )

        self.wait(3)
        self.clear_scene()

        header = self.heading(
            "SECTION 6",
            "Expand the remaining squared error"
        )

        eq22 = MathTex(
            r"\mathbb{E}_{\mathbf{x},y}"
            r"[(\bar{h}(\mathbf{x})-y)^2]"
            r"\\[8pt]"
            r"="
            r"\mathbb{E}_{\mathbf{x}}"
            r"[(\bar{h}(\mathbf{x})-\bar{y}(\mathbf{x}))^2]"
            r"\\[8pt]"
            r"+\mathbb{E}_{\mathbf{x},y}"
            r"[(\bar{y}(\mathbf{x})-y)^2]"
            r"\\[8pt]"
            r"+2\mathbb{E}_{\mathbf{x},y}"
            r"[(\bar{h}(\mathbf{x})-\bar{y}(\mathbf{x}))"
            r"(\bar{y}(\mathbf{x})-y)]"
        ).scale(0.59).move_to(ORIGIN)

        self.play(Write(eq22))
        self.wait(4)
        self.clear_scene()

        # ====================================================
        # SECTION 7: WHY THE SECOND CROSS TERM IS ZERO
        # ====================================================

        header = self.heading(
            "SECTION 7",
            "Why does the second cross-term vanish?"
        )

        eq23 = MathTex(
            r"\mathbb{E}_{y\mid\mathbf{x}}"
            r"[\bar{y}(\mathbf{x})-y]"
            r"\\[8pt]"
            r"="
            r"\bar{y}(\mathbf{x})"
            r"-\mathbb{E}_{y\mid\mathbf{x}}[y]"
            r"\\[8pt]"
            r"="
            r"\bar{y}(\mathbf{x})-\bar{y}(\mathbf{x})"
            r"=0"
        ).scale(0.75).move_to(UP * 0.3)

        self.play(Write(eq23))

        desc = self.explanation(
            "The expected label is the conditional mean of y given x.",
            position=DOWN * 1.5
        )

        self.wait(4)
        self.clear_scene()

        # ====================================================
        # SECTION 8: FINAL DECOMPOSITION
        # ====================================================

        header = self.heading(
            "SECTION 8",
            "The Bias–Variance–Noise decomposition"
        )

        final_eq = MathTex(
            r"\underbrace{\mathbb{E}_{\mathbf{x},y,D}"
            r"[(h_D(\mathbf{x})-y)^2]}_{\text{Expected Test Error}}"
            r"\\[12pt]"
            r"="
            r"\underbrace{\mathbb{E}_{\mathbf{x},D}"
            r"[(h_D(\mathbf{x})-\bar{h}(\mathbf{x}))^2]}"
            r"_{\text{Variance}}"
            r"\\[10pt]"
            r"+"
            r"\underbrace{\mathbb{E}_{\mathbf{x}}"
            r"[(\bar{h}(\mathbf{x})-\bar{y}(\mathbf{x}))^2]}"
            r"_{\text{Bias}^2}"
            r"\\[10pt]"
            r"+"
            r"\underbrace{\mathbb{E}_{\mathbf{x},y}"
            r"[(\bar{y}(\mathbf{x})-y)^2]}"
            r"_{\text{Noise}}"
        ).scale(0.65).move_to(ORIGIN)

        self.play(Write(final_eq))
        self.wait(5)
        self.clear_scene()

        # # ====================================================
        # # SECTION 9: INTERPRETATION
        # # ====================================================

        # header = self.heading(
        #     "SECTION 9",
        #     "What do the three terms mean?"
        # )

        # variance = VGroup(
        #     Text("VARIANCE", font_size=29, color=BLUE_C, weight=BOLD),
        #     Text(
        #         "How much does the learned model change\n"
        #         "when the training dataset changes?",
        #         font_size=23
        #     )
        # ).arrange(DOWN, buff=0.25).move_to(UP * 1.5)

        # bias = VGroup(
        #     Text("BIAS SQUARED", font_size=29, color=YELLOW, weight=BOLD),
        #     Text(
        #         "How far is the average model prediction\n"
        #         "from the expected label?",
        #         font_size=23
        #     )
        # ).arrange(DOWN, buff=0.25).move_to(ORIGIN)

        # noise = VGroup(
        #     Text("NOISE", font_size=29, color=RED_C, weight=BOLD),
        #     Text(
        #         "How much uncertainty is inherent\n"
        #         "in the data itself?",
        #         font_size=23
        #     )
        # ).arrange(DOWN, buff=0.25).move_to(DOWN * 1.5)

        # self.play(FadeIn(variance))
        # self.wait(2)
        # self.play(FadeIn(bias))
        # self.wait(2)
        # self.play(FadeIn(noise))
        # self.wait(3)

        # self.clear_scene()

        # # ====================================================
        # # SECTION 10: BIAS–VARIANCE TRADEOFF GRAPH
        # # ====================================================

        # header = self.heading(
        #     "SECTION 10",
        #     "The bias–variance tradeoff"
        # )

        # axes = Axes(
        #     x_range=[0, 10, 2],
        #     y_range=[0, 10, 2],
        #     x_length=9,
        #     y_length=4.5,
        #     axis_config={"include_numbers": True}
        # ).shift(DOWN * 0.4)

        # x_label = Text(
        #     "Model Complexity",
        #     font_size=21
        # ).next_to(axes, DOWN)

        # y_label = Text(
        #     "Error",
        #     font_size=21
        # ).rotate(PI / 2).next_to(axes, LEFT)

        # bias_curve = axes.plot(
        #     lambda x: 7 * np.exp(-0.35 * x) + 0.5,
        #     x_range=[0, 10],
        #     color=YELLOW
        # )

        # variance_curve = axes.plot(
        #     lambda x: 0.075 * x**2 + 0.3,
        #     x_range=[0, 10],
        #     color=BLUE_C
        # )

        # total_curve = axes.plot(
        #     lambda x: (
        #         7 * np.exp(-0.35 * x)
        #         + 0.075 * x**2
        #         + 0.8
        #     ),
        #     x_range=[0, 10],
        #     color=GREEN
        # )

        # bias_label = Text(
        #     "Bias²",
        #     color=YELLOW,
        #     font_size=22
        # ).move_to(axes.c2p(2, 5))

        # variance_label = Text(
        #     "Variance",
        #     color=BLUE_C,
        #     font_size=22
        # ).move_to(axes.c2p(8, 6))

        # total_label = Text(
        #     "Total error",
        #     color=GREEN,
        #     font_size=22
        # ).move_to(axes.c2p(5.5, 5.7))

        # self.play(Create(axes))
        # self.play(
        #     FadeIn(x_label),
        #     FadeIn(y_label)
        # )

        # self.play(Create(bias_curve))
        # self.play(FadeIn(bias_label))

        # self.play(Create(variance_curve))
        # self.play(FadeIn(variance_label))

        # self.play(Create(total_curve))
        # self.play(FadeIn(total_label))

        # self.wait(4)
        # self.clear_scene()

        # # ====================================================
        # # CONCLUSION
        # # ====================================================

        # conclusion = Text(
        #     "Expected Test Error",
        #     font_size=38,
        #     weight=BOLD
        # ).move_to(UP * 1.3)

        # equation = MathTex(
        #     r"="
        #     r"\underbrace{\text{Bias}^2}_{\text{Model assumptions}}"
        #     r"+"
        #     r"\underbrace{\text{Variance}}_{\text{Sensitivity to data}}"
        #     r"+"
        #     r"\underbrace{\text{Noise}}_{\text{Data uncertainty}}"
        # ).scale(0.75)

        # equation.next_to(conclusion, DOWN, buff=0.6)

        # final_text = Text(
        #     "Good generalization requires balancing bias and variance.",
        #     font_size=25,
        #     color=YELLOW
        # ).next_to(equation, DOWN, buff=0.9)

        # self.play(Write(conclusion))
        # self.play(Write(equation))
        # self.play(FadeIn(final_text))

        # self.wait(5)


        # ====================================================
        # SECTION 9: INTUITIVE EXPLANATION USING DARTBOARDS
        # ====================================================

        header = self.heading(
            "SECTION 9",
            "Understanding bias and variance intuitively"
        )

        self.wait(2)
        self.clear_scene()

        header = self.heading(
            "SECTION 9A",
            "Imagine throwing darts at a target"
        )

        intro = Text(
            "Each dart represents a prediction made by a model.",
            font_size=25
        ).move_to(UP * 1.5)

        self.play(FadeIn(intro))

        def make_target(center, points):
            target = VGroup(
                Circle(radius=0.85, color=WHITE, stroke_width=2),
                Circle(radius=0.57, color=WHITE, stroke_width=2),
                Circle(radius=0.28, color=WHITE, stroke_width=2),
                Dot(radius=0.055, color=GREEN)
            )

            target.move_to(center)

            dots = VGroup()
            for px, py in points:
                dots.add(
                    Dot(
                        point=center + RIGHT * px + UP * py,
                        radius=0.065,
                        color=RED
                    )
                )

            return VGroup(target, dots)

        # High bias, low variance:
        # Consistent predictions, but systematically wrong.
        target1 = make_target(
            LEFT * 4 + DOWN * 0.3,
            [
                (0.35, 0.25),
                (0.42, 0.29),
                (0.38, 0.33),
                (0.45, 0.24),
                (0.32, 0.30)
            ]
        )

        # Low bias, high variance:
        # Predictions spread around the correct answer.
        target2 = make_target(
            DOWN * 0.3,
            [
                (-0.45, 0.35),
                (0.42, 0.30),
                (-0.35, -0.40),
                (0.48, -0.35),
                (0.05, 0.55)
            ]
        )

        # Low bias, low variance:
        # Predictions cluster around the target.
        target3 = make_target(
            RIGHT * 4 + DOWN * 0.3,
            [
                (-0.07, 0.05),
                (0.08, 0.06),
                (-0.05, -0.08),
                (0.10, -0.04),
                (0.02, 0.10)
            ]
        )

        self.play(FadeIn(target1))
        self.play(FadeIn(target2))
        self.play(FadeIn(target3))

        labels = VGroup(
            Text("High bias", color=YELLOW, font_size=24),
            Text("High variance", color=BLUE_C, font_size=24),
            Text("Low bias", color=GREEN, font_size=24)
        )

        labels[0].next_to(target1, DOWN, buff=0.35)
        labels[1].next_to(target2, DOWN, buff=0.35)
        labels[2].next_to(target3, DOWN, buff=0.35)

        self.play(FadeIn(labels))
        self.wait(5)

        explanation = Text(
            "A good model should be both accurate and consistent.",
            font_size=25,
            color=YELLOW
        ).to_edge(DOWN, buff=0.3)

        self.play(FadeIn(explanation))
        self.wait(4)
        self.clear_scene()

        # # ====================================================
        # # SECTION 9B: BIAS
        # # ====================================================

        # header = self.heading(
        #     "SECTION 9B",
        #     "Bias: Is the model consistently wrong?"
        # )

        # bias_target = make_target(
        #     LEFT * 2.8,
        #     [
        #         (0.35, 0.25),
        #         (0.42, 0.29),
        #         (0.38, 0.33),
        #         (0.45, 0.24),
        #         (0.32, 0.30)
        #     ]
        # )

        # self.play(FadeIn(bias_target))

        # bias_text = VGroup(
        #     Text(
        #         "The predictions are close to one another,",
        #         font_size=24
        #     ),
        #     Text(
        #         "but far from the correct answer.",
        #         font_size=24,
        #         color=YELLOW
        #     )
        # ).arrange(DOWN, buff=0.2).move_to(RIGHT * 2.3)

        # self.play(FadeIn(bias_text))

        # bias_eq = MathTex(
        #     r"\text{Bias}^2",
        #     color=YELLOW
        # ).scale(1.2).to_edge(DOWN, buff=0.5)

        # self.play(Write(bias_eq))
        # self.wait(6)
        # self.clear_scene()

        # ====================================================
        # SECTION 9B: BIAS
        # ====================================================

        header = self.heading(
            "SECTION 9B",
            "Bias: Is the model consistently wrong?"
        )

        bias_target = make_target(
            LEFT * 2.8,
            [
                (0.35, 0.25),
                (0.42, 0.29),
                (0.38, 0.33),
                (0.45, 0.24),
                (0.32, 0.30)
            ]
        )

        self.play(FadeIn(bias_target))

        bias_text = VGroup(
            Text(
                "The predictions are close to one another,",
                font_size=24
            ),
            Text(
                "but far from the correct answer.",
                font_size=24,
                color=YELLOW
            )
        ).arrange(DOWN, buff=0.2).move_to(RIGHT * 2.3)

        self.play(FadeIn(bias_text))
        self.wait(2)

        # Step 1: Introduce the equation
        bias_eq = MathTex(
            r"\mathrm{Bias}^2(x)",
            r"=",
            r"\left(",
            r"\mathbb{E}_{D\sim P^n}[h_D(x)]",
            r"-",
            r"\mathbb{E}[Y\mid x]",
            r"\right)^2",
            font_size=32
        ).scale(0.95).to_edge(DOWN, buff=0.5)

        bias_eq[0].set_color(YELLOW)
        bias_eq[3].set_color(BLUE)
        bias_eq[5].set_color(GREEN)

        self.play(Write(bias_eq))
        self.wait(3)

        # Step 2: Explain average prediction
        avg_prediction_text = Text(
            "Average prediction across different training datasets",
            font_size=21,
            color=BLUE
        ).move_to(RIGHT * 2.3 + UP * 0.5)

        self.play(FadeIn(avg_prediction_text))
        self.play(Indicate(bias_eq[3], color=BLUE))
        self.wait(3)
        self.play(FadeOut(avg_prediction_text))

        # Step 3: Explain expected target
        expected_target_text = Text(
            "Expected correct answer for this input",
            font_size=21,
            color=GREEN
        ).move_to(RIGHT * 2.3 + UP * 0.5)

        self.play(FadeIn(expected_target_text))
        self.play(Indicate(bias_eq[5], color=GREEN))
        self.wait(3)
        self.play(FadeOut(expected_target_text))

        # Step 4: Show simplified notation
        bias_short = MathTex(
            r"\mathrm{Bias}^2(x)",
            r"=",
            r"\left(\bar h(x)-\bar y(x)\right)^2",
            font_size=36
        ).move_to(bias_eq)

        bias_short[0].set_color(YELLOW)
        bias_short[2].set_color(BLUE)

        self.play(Transform(bias_eq, bias_short))
        self.wait(3)

        # Step 5: Final takeaway
        bias_conclusion = Text(
            "Bias measures how far the average prediction is from the target.",
            font_size=22,
            color=YELLOW
        ).to_edge(UP, buff=1.0)

        self.play(FadeIn(bias_conclusion))
        self.wait(5)

        self.clear_scene()
        # # ====================================================
        # # SECTION 9C: VARIANCE
        # # ====================================================

        # header = self.heading(
        #     "SECTION 9C",
        #     "Variance: Do predictions change too much?"
        # )

        # variance_target = make_target(
        #     LEFT * 2.8,
        #     [
        #         (-0.45, 0.35),
        #         (0.42, 0.30),
        #         (-0.35, -0.40),
        #         (0.48, -0.35),
        #         (0.05, 0.55)
        #     ]
        # )

        # self.play(FadeIn(variance_target))

        # variance_text = VGroup(
        #     Text(
        #         "Different training datasets",
        #         font_size=24
        #     ),
        #     Text(
        #         "produce very different predictions.",
        #         font_size=24,
        #         color=BLUE_C
        #     )
        # ).arrange(DOWN, buff=0.2).move_to(RIGHT * 2.3)

        # self.play(FadeIn(variance_text))

        # variance_eq = MathTex(
        #     r"\text{Variance}",
        #     color=BLUE_C
        # ).scale(1.2).to_edge(DOWN, buff=0.5)

        # self.play(Write(variance_eq))
        # self.wait(6)
        # self.clear_scene()
                # ====================================================
        # SECTION 9C: VARIANCE
        # ====================================================

        header = self.heading(
            "SECTION 9C",
            "Variance: Do predictions change too much?"
        )

        variance_target = make_target(
            LEFT * 2.8,
            [
                (-0.45, 0.35),
                (0.42, 0.30),
                (-0.35, -0.40),
                (0.48, -0.35),
                (0.05, 0.55)
            ]
        )

        self.play(FadeIn(variance_target))

        variance_text = VGroup(
            Text(
                "Different training datasets",
                font_size=24
            ),
            Text(
                "produce very different predictions.",
                font_size=24,
                color=BLUE_C
            )
        ).arrange(DOWN, buff=0.2).move_to(RIGHT * 2.3)

        self.play(FadeIn(variance_text))
        self.wait(2)

        # Step 1: Introduce the mathematical definition
        variance_eq = MathTex(
            r"\mathrm{Var}(h_D(x))",
            r"=",
            r"\mathbb{E}_{D\sim P^n}",
            r"\left[",
            r"\left(h_D(x)-\bar h(x)\right)^2",
            r"\right]",
            font_size=34
        ).scale(0.95).to_edge(DOWN, buff=0.5)

        variance_eq[0].set_color(BLUE_C)
        variance_eq[4].set_color(YELLOW)

        self.play(Write(variance_eq))
        self.wait(3)

        # Step 2: Explain individual prediction
        individual_prediction_text = Text(
            "Prediction from one particular training dataset",
            font_size=21,
            color=YELLOW
        ).move_to(RIGHT * 2.3 + UP * 0.5)

        self.play(FadeIn(individual_prediction_text))
        self.play(Indicate(variance_eq[4], color=YELLOW))
        self.wait(3)
        self.play(FadeOut(individual_prediction_text))

        # Step 3: Explain average prediction
        average_prediction_text = Text(
            "Average prediction across all training datasets",
            font_size=21,
            color=BLUE
        ).move_to(RIGHT * 2.3 + UP * 0.5)

        self.play(FadeIn(average_prediction_text))
        self.play(Indicate(variance_eq[4], color=BLUE))
        self.wait(3)
        self.play(FadeOut(average_prediction_text))

        # Step 4: Show the simplified interpretation
        variance_short = MathTex(
            r"\mathrm{Variance}(x)",
            r"=",
            r"\mathbb{E}_{D}",
            r"\left[(h_D(x)-\bar h(x))^2\right]",
            font_size=34
        ).move_to(variance_eq)

        variance_short[0].set_color(BLUE_C)
        variance_short[3].set_color(YELLOW)

        self.play(Transform(variance_eq, variance_short))
        self.wait(3)

        # Step 5: Final takeaway
        variance_conclusion = Text(
            "Variance measures how much predictions fluctuate around their average.",
            font_size=21,
            color=BLUE_C
        ).to_edge(UP, buff=1.0)

        self.play(FadeIn(variance_conclusion))
        self.wait(5)

        self.clear_scene()

        # ====================================================
        # SECTION 9D: NOISE
        # ====================================================

        header = self.heading(
            "SECTION 9D",
            "Noise: Some uncertainty is unavoidable"
        )

        noise_intro = Text(
            "Imagine predicting the price of a house.",
            font_size=26
        ).move_to(UP * 1.5)

        self.play(FadeIn(noise_intro))

        # Simple house illustrations
        def make_house(center, price):
            body = Square(
                side_length=0.85,
                color=BLUE_C,
                fill_opacity=0.25
            ).move_to(center)

            roof = Polygon(
                center + LEFT * 0.55 + UP * 0.42,
                center + UP * 1.0,
                center + RIGHT * 0.55 + UP * 0.42,
                color=YELLOW,
                fill_color=YELLOW,
                fill_opacity=0.35
            )

            door = Rectangle(
                width=0.22,
                height=0.42,
                color=WHITE
            ).move_to(center + DOWN * 0.22)

            price_text = Text(
                price,
                font_size=22,
                color=GREEN
            ).next_to(body, DOWN, buff=0.25)

            return VGroup(body, roof, door, price_text)

        house1 = make_house(LEFT * 3 + DOWN * 0.3, "₹50 lakh")
        house2 = make_house(DOWN * 0.3, "₹53 lakh")
        house3 = make_house(RIGHT * 3 + DOWN * 0.3, "₹48 lakh")

        self.play(
            FadeIn(house1),
            FadeIn(house2),
            FadeIn(house3)
        )

        noise_text = Text(
            "Similar houses can still sell at different prices.",
            font_size=24,
            color=YELLOW
        ).to_edge(DOWN, buff=0.8)

        self.play(FadeIn(noise_text))
        self.wait(4)

        noise_eq = MathTex(
            r"\text{Noise}"
            r"="
            r"\mathbb{E}_{\mathbf{x},y}"
            r"[(\bar{y}(\mathbf{x})-y)^2]"
        ).scale(0.75).to_edge(DOWN, buff=0.15)

        self.play(ReplacementTransform(noise_text, noise_eq))
        self.wait(6)
        self.clear_scene()

        # ====================================================
        # SECTION 10: FINAL MATHEMATICAL EQUATION
        # ====================================================

        header = self.heading(
            "SECTION 10",
            "Putting everything together"
        )

        final_eq = MathTex(
            r"\underbrace{\mathbb{E}_{\mathbf{x},y,D}"
            r"[(h_D(\mathbf{x})-y)^2]}_{\text{Expected Test Error}}"
            r"\\[14pt]"
            r"="
            r"\underbrace{\mathbb{E}_{\mathbf{x}}"
            r"[(\bar{h}(\mathbf{x})-\bar{y}(\mathbf{x}))^2]}"
            r"_{\text{Bias}^2}"
            r"\\[12pt]"
            r"+"
            r"\underbrace{\mathbb{E}_{\mathbf{x},D}"
            r"[(h_D(\mathbf{x})-\bar{h}(\mathbf{x}))^2]}"
            r"_{\text{Variance}}"
            r"\\[12pt]"
            r"+"
            r"\underbrace{\mathbb{E}_{\mathbf{x},y}"
            r"[(\bar{y}(\mathbf{x})-y)^2]}"
            r"_{\text{Noise}}"
        ).scale(0.62).move_to(ORIGIN)

        self.play(Write(final_eq))
        self.wait(4)

        # Highlight each term individually
        bias_box = SurroundingRectangle(
            final_eq[0][0:2],
            color=YELLOW,
            buff=0.12
        )

        self.play(Create(bias_box))
        self.wait(5)

        self.play(FadeOut(bias_box))

        variance_box = SurroundingRectangle(
            final_eq[0][2:4],
            color=BLUE_C,
            buff=0.12
        )

        self.play(Create(variance_box))
        self.wait(5)

        self.play(FadeOut(variance_box))

        noise_box = SurroundingRectangle(
            final_eq[0][4:6],
            color=RED_C,
            buff=0.12
        )

        self.play(Create(noise_box))
        self.wait(5)

        self.play(FadeOut(noise_box))
        self.wait(5)
        self.clear_scene()

        # ====================================================
        # SECTION 11: BUILD THE GRAPH STEP BY STEP
        # ====================================================

        header = self.heading(
            "SECTION 11",
            "What happens as model complexity increases?"
        )

        axes = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 10, 2],
            x_length=9,
            y_length=4.5,
            axis_config={
                "include_numbers": True
            }
        ).shift(DOWN * 0.35)

        x_label = Text(
            "Model complexity",
            font_size=21
        ).next_to(axes, DOWN)

        y_label = Text(
            "Error",
            font_size=21
        ).rotate(PI / 2).next_to(axes, LEFT)

        self.play(Create(axes))
        self.play(
            FadeIn(x_label),
            FadeIn(y_label)
        )

        # Illustrative functions:
        # Bias^2 decreases with model complexity.
        # Variance increases with model complexity.
        # Noise is constant.

        bias_function = lambda x: (
            6 * np.exp(-0.45 * x) + 0.3
        )

        variance_function = lambda x: (
            0.055 * x**2 + 0.2
        )

        noise_function = lambda x: 0.8

        total_function = lambda x: (
            bias_function(x)
            + variance_function(x)
            + noise_function(x)
        )

        bias_curve = axes.plot(
            bias_function,
            x_range=[0, 10],
            color=YELLOW
        )

        variance_curve = axes.plot(
            variance_function,
            x_range=[0, 10],
            color=BLUE_C
        )

        noise_curve = axes.plot(
            noise_function,
            x_range=[0, 10],
            color=RED_C
        )

        total_curve = axes.plot(
            total_function,
            x_range=[0, 10],
            color=GREEN
        )

        # First: Bias squared
        self.play(Create(bias_curve))

        bias_label = Text(
            "Bias²",
            font_size=23,
            color=YELLOW
        ).move_to(axes.c2p(1.5, 4.7))

        self.play(FadeIn(bias_label))

        bias_explanation = Text(
            "More complex models can reduce systematic error.",
            font_size=22,
            color=YELLOW
        ).to_edge(DOWN, buff=0.85)

        self.play(FadeIn(bias_explanation))
        self.wait(7)
        self.play(FadeOut(bias_explanation))

        # Second: Variance
        self.play(Create(variance_curve))

        variance_label = Text(
            "Variance",
            font_size=23,
            color=BLUE_C
        ).move_to(axes.c2p(8, 5.4))

        self.play(FadeIn(variance_label))

        variance_explanation = Text(
            "But complex models may become sensitive to training data.",
            font_size=22,
            color=BLUE_C
        ).to_edge(DOWN, buff=0.85)

        self.play(FadeIn(variance_explanation))
        self.wait(7)
        self.play(FadeOut(variance_explanation))

        # Third: Noise
        self.play(Create(noise_curve))

        noise_label = Text(
            "Noise",
            font_size=23,
            color=RED_C
        ).move_to(axes.c2p(8.5, 1.25))

        self.play(FadeIn(noise_label))

        noise_explanation = Text(
            "Noise remains, even with a perfect learning algorithm.",
            font_size=22,
            color=RED_C
        ).to_edge(DOWN, buff=0.85)

        self.play(FadeIn(noise_explanation))
        self.wait(7)
        self.play(FadeOut(noise_explanation))

        # Finally: Total expected test error
        self.play(Create(total_curve))

        total_label = Text(
            "Total test error",
            font_size=23,
            color=GREEN
        ).move_to(axes.c2p(5.5, 6.5))

        self.play(FadeIn(total_label))

        total_explanation = Text(
            "The total error is the sum of all three terms.",
            font_size=23,
            color=GREEN
        ).to_edge(DOWN, buff=0.85)

        self.play(FadeIn(total_explanation))
        self.wait(8)
        self.clear_scene()

        # ====================================================
        # SECTION 12: FINAL TAKEAWAY
        # ====================================================

        header = self.heading(
            "FINAL THOUGHT",
            "What should we remember?"
        )

        takeaway = VGroup(
            Text(
                "Bias",
                color=YELLOW,
                font_size=30,
                weight=BOLD
            ),
            Text(
                "Is the model systematically wrong?",
                font_size=24
            ),
            Text(
                "Variance",
                color=BLUE_C,
                font_size=30,
                weight=BOLD
            ),
            Text(
                "Does the model change too much with the data?",
                font_size=24
            ),
            Text(
                "Noise",
                color=RED_C,
                font_size=30,
                weight=BOLD
            ),
            Text(
                "What uncertainty cannot be explained?",
                font_size=24
            )
        ).arrange(DOWN, buff=0.22)

        takeaway.move_to(ORIGIN)

        for item in takeaway:
            self.play(FadeIn(item))
            self.wait(2)

        self.wait(6)
        self.clear_scene()

        # final_message = Text(
        #     "The goal is not to eliminate bias or variance individually.\n"
        #     "It is to find the right balance for good generalization.",
        #     font_size=27,
        #     line_spacing=1.2,
        #     color=YELLOW,
        #     text_align="center"
        # )
        final_message = Text(
            "The goal is not to eliminate bias or variance individually.\n"
            "It is to find the right balance for good generalization.",
            font_size=27,
            line_spacing=1.2,
            color=YELLOW
        ).move_to(ORIGIN)

        self.play(Write(final_message))
        self.wait(8)

