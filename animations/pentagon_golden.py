
# # # # # # from manim import *
# # # # # # import numpy as np


# # # # # # class PentagonGoldenRatio(Scene):

# # # # # #     def line_intersection(self, p1, p2, q1, q2):
# # # # # #         r = p2 - p1
# # # # # #         s = q2 - q1

# # # # # #         denominator = np.cross(r, s)

# # # # # #         if abs(denominator) < 1e-10:
# # # # # #             return None

# # # # # #         t = np.cross(q1 - p1, s) / denominator

# # # # # #         return p1 + t * r

# # # # # #     def construct(self):

# # # # # #         self.camera.background_color = "#101014"

# # # # # #         R = 2.5

# # # # # #         angles = [
# # # # # #             PI/2 - i * TAU/5
# # # # # #             for i in range(5)
# # # # # #         ]

# # # # # #         V = [
# # # # # #             R * np.array([
# # # # # #                 np.cos(a),
# # # # # #                 np.sin(a),
# # # # # #                 0
# # # # # #             ])
# # # # # #             for a in angles
# # # # # #         ]

# # # # # #         # --------------------------------
# # # # # #         # Geometry definitions
# # # # # #         # --------------------------------

# # # # # #         sides = VGroup(*[
# # # # # #             Line(V[i], V[(i+1) % 5])
# # # # # #             for i in range(5)
# # # # # #         ])

# # # # # #         pairs = [
# # # # # #             (0, 2), (2, 4), (4, 1),
# # # # # #             (1, 3), (3, 0)
# # # # # #         ]

# # # # # #         diagonals = VGroup(*[
# # # # # #             Line(V[i], V[j])
# # # # # #             for i, j in pairs
# # # # # #         ])

# # # # # #         sides.set_stroke(WHITE, 2)
# # # # # #         diagonals.set_stroke(GREY_D, 1.5)

# # # # # #         # --------------------------------
# # # # # #         # 1. Draw pentagon
# # # # # #         # --------------------------------

# # # # # #         self.play(Create(sides), run_time=0.8)
# # # # # #         self.wait(0.3)

# # # # # #         # --------------------------------
# # # # # #         # 2. Draw diagonals progressively
# # # # # #         # --------------------------------

# # # # # #         self.play(
# # # # # #             LaggedStart(
# # # # # #                 *[Create(line) for line in diagonals],
# # # # # #                 lag_ratio=0.2
# # # # # #             ),
# # # # # #             run_time=1.2
# # # # # #         )

# # # # # #         self.wait(0.3)

# # # # # #         # --------------------------------
# # # # # #         # 3. Highlight golden-ratio pairs
# # # # # #         # --------------------------------

# # # # # #         for i in range(5):

# # # # # #             side_highlight = Line(
# # # # # #                 V[i],
# # # # # #                 V[(i+1) % 5],
# # # # # #                 color="#FFD700",
# # # # # #                 stroke_width=8
# # # # # #             )

# # # # # #             diagonal_highlight = Line(
# # # # # #                 V[i],
# # # # # #                 V[(i+2) % 5],
# # # # # #                 color="#00D9FF",
# # # # # #                 stroke_width=8
# # # # # #             )

# # # # # #             self.play(
# # # # # #                 Create(side_highlight),
# # # # # #                 Create(diagonal_highlight),
# # # # # #                 run_time=0.25
# # # # # #             )

# # # # # #             self.wait(0.25)

# # # # # #             self.play(
# # # # # #                 FadeOut(side_highlight),
# # # # # #                 FadeOut(diagonal_highlight),
# # # # # #                 run_time=0.2
# # # # # #             )

# # # # # #         # --------------------------------
# # # # # #         # 4. Calculate diagonal intersections
# # # # # #         # --------------------------------

# # # # # #         # intersection_points = []

# # # # # #         # for i in range(len(pairs)):
# # # # # #         #     for j in range(i + 1, len(pairs)):

# # # # # #         #         p1 = V[pairs[i][0]][:2]
# # # # # #         #         p2 = V[pairs[i][1]][:2]

# # # # # #         #         q1 = V[pairs[j][0]][:2]
# # # # # #         #         q2 = V[pairs[j][1]][:2]

# # # # # #         #         intersection = self.line_intersection(
# # # # # #         #             p1, p2, q1, q2
# # # # # #         #         )

# # # # # #         #         if intersection is not None:

# # # # # #         #             point = np.array([
# # # # # #         #                 intersection[0],
# # # # # #         #                 intersection[1],
# # # # # #         #                 0
# # # # # #         #             ])

# # # # # #         #             if not any(
# # # # # #         #                 np.linalg.norm(point - existing) < 0.001
# # # # # #         #                 for existing in intersection_points
# # # # # #         #             ):
# # # # # #         #                 intersection_points.append(point)

# # # # # #         # # --------------------------------
# # # # # #         # # 5. Mark intersection points
# # # # # #         # # --------------------------------

# # # # # #         # dots = VGroup(*[
# # # # # #         #     Dot(point, radius=0.055, color=WHITE)
# # # # # #         #     for point in intersection_points
# # # # # #         # ])

# # # # # #         # self.play(
# # # # # #         #     FadeIn(dots),
# # # # # #         #     run_time=0.4
# # # # # #         # )

# # # # # #         # self.wait(1)



# # # # # #         # --------------------------------
# # # # # #         # 4. Calculate diagonal intersections
# # # # # #         # --------------------------------

# # # # # #         diagonal_intersections = [[] for _ in pairs]

# # # # # #         for i in range(len(pairs)):
# # # # # #             for j in range(i + 1, len(pairs)):

# # # # # #                 p1 = V[pairs[i][0]][:2]
# # # # # #                 p2 = V[pairs[i][1]][:2]

# # # # # #                 q1 = V[pairs[j][0]][:2]
# # # # # #                 q2 = V[pairs[j][1]][:2]

# # # # # #                 intersection = self.line_intersection(
# # # # # #                     p1, p2, q1, q2
# # # # # #                 )

# # # # # #                 if intersection is not None:

# # # # # #                     point = np.array([
# # # # # #                         intersection[0],
# # # # # #                         intersection[1],
# # # # # #                         0
# # # # # #                     ])

# # # # # #                     diagonal_intersections[i].append(point)
# # # # # #                     diagonal_intersections[j].append(point)

# # # # # #         # --------------------------------
# # # # # #         # 5. Mark all intersection points
# # # # # #         # --------------------------------

# # # # # #         all_points = []

# # # # # #         for group in diagonal_intersections:
# # # # # #             for point in group:
# # # # # #                 if not any(
# # # # # #                     np.linalg.norm(point - existing) < 0.001
# # # # # #                     for existing in all_points
# # # # # #                 ):
# # # # # #                     all_points.append(point)

# # # # # #         dots = VGroup(*[
# # # # # #             Dot(point, radius=0.055, color=WHITE)
# # # # # #             for point in all_points
# # # # # #         ])

# # # # # #         self.play(FadeIn(dots), run_time=0.4)
# # # # # #         self.wait(0.4)



# # # # # #         # # --------------------------------
# # # # # #         # # 6. Highlight golden ratio simultaneously
# # # # # #         # # --------------------------------

# # # # # #         # for i, (start_idx, end_idx) in enumerate(pairs):

# # # # # #         #     start = V[start_idx]
# # # # # #         #     end = V[end_idx]

# # # # # #         #     points = sorted(
# # # # # #         #         diagonal_intersections[i],
# # # # # #         #         key=lambda p: np.dot(
# # # # # #         #             p - start,
# # # # # #         #             end - start
# # # # # #         #         )
# # # # # #         #     )

# # # # # #         #     points = [start] + points + [end]

# # # # # #         #     # Three sections: short, long, short

# # # # # #         #     short_1 = Line(
# # # # # #         #         points[0], points[1],
# # # # # #         #         color="#00D9FF",
# # # # # #         #         stroke_width=8
# # # # # #         #     )

# # # # # #         #     long_segment = Line(
# # # # # #         #         points[1], points[2],
# # # # # #         #         color="#FFD700",
# # # # # #         #         stroke_width=8
# # # # # #         #     )

# # # # # #         #     short_2 = Line(
# # # # # #         #         points[2], points[3],
# # # # # #         #         color="#00D9FF",
# # # # # #         #         stroke_width=8
# # # # # #         #     )

# # # # # #         #     # All three sections appear together
# # # # # #         #     self.play(
# # # # # #         #         Create(short_1),
# # # # # #         #         Create(long_segment),
# # # # # #         #         Create(short_2),
# # # # # #         #         run_time=0.5
# # # # # #         #     )

# # # # # #         #     self.wait(0.6)

# # # # # #         #     self.play(
# # # # # #         #         FadeOut(short_1),
# # # # # #         #         FadeOut(long_segment),
# # # # # #         #         FadeOut(short_2),
# # # # # #         #         run_time=0.2
# # # # # #         #     )


# # # # # #         # --------------------------------
# # # # # #         # 6. Highlight the three golden ratios
# # # # # #         # --------------------------------

# # # # # #         # Define reference vertices
# # # # # #         A = V[4]
# # # # # #         B = V[0]
# # # # # #         C = V[1]

# # # # # #         # D is intersection of AC and BD
# # # # # #         D = self.line_intersection(
# # # # # #             A[:2], C[:2],
# # # # # #             B[:2], V[2][:2]
# # # # # #         )

# # # # # #         D = np.array([D[0], D[1], 0])

# # # # # #         GOLD = "#FFD700"
# # # # # #         CYAN = "#00D9FF"

# # # # # #         # Create comparison pairs
# # # # # #         comparisons = [
# # # # # #             # AD / DC
# # # # # #             (
# # # # # #                 Line(A, D, color=GOLD, stroke_width=9),
# # # # # #                 Line(D, C, color=CYAN, stroke_width=9)
# # # # # #             ),

# # # # # #             # AC / AD
# # # # # #             (
# # # # # #                 Line(A, C, color=GOLD, stroke_width=9),
# # # # # #                 Line(A, D, color=CYAN, stroke_width=9)
# # # # # #             ),

# # # # # #             # AC / AB
# # # # # #             (
# # # # # #                 Line(A, C, color=GOLD, stroke_width=9),
# # # # # #                 Line(A, B, color=CYAN, stroke_width=9)
# # # # # #             )
# # # # # #         ]

# # # # # #         # Animate each comparison
# # # # # #         for numerator, denominator in comparisons:

# # # # # #             self.play(
# # # # # #                 Create(numerator),
# # # # # #                 Create(denominator),
# # # # # #                 run_time=0.5
# # # # # #             )

# # # # # #             self.wait(0.8)

# # # # # #             self.play(
# # # # # #                 FadeOut(numerator),
# # # # # #                 FadeOut(denominator),
# # # # # #                 run_time=0.2
# # # # # #             )


# # # # # #         # --------------------------------
# # # # # #         # 7. Fade out
# # # # # #         # --------------------------------

# # # # # #         self.play(
# # # # # #             FadeOut(VGroup(sides, diagonals, dots)),
# # # # # #             run_time=0.5
# # # # # #         )


# # # # # #         # --------------------------------
# # # # # #         # 6. Fade out
# # # # # #         # --------------------------------

# # # # # #         self.play(
# # # # # #             FadeOut(VGroup(sides, diagonals, dots)),
# # # # # #             run_time=0.5
# # # # # #         )


# # # # # from manim import *
# # # # # import numpy as np


# # # # # class PentagonGoldenRatio(Scene):

# # # # #     def line_intersection(self, p1, p2, q1, q2):
# # # # #         r = p2 - p1
# # # # #         s = q2 - q1

# # # # #         denominator = r[0] * s[1] - r[1] * s[0]

# # # # #         if abs(denominator) < 1e-10:
# # # # #             return None

# # # # #         qp = q1 - p1

# # # # #         t = (
# # # # #             qp[0] * s[1] - qp[1] * s[0]
# # # # #         ) / denominator

# # # # #         return p1 + t * r

# # # # #     def highlight_line(self, P, Q, color):

# # # # #         return Line(
# # # # #             P, Q,
# # # # #             color=color,
# # # # #             stroke_width=7,
# # # # #             stroke_opacity=0.75
# # # # #         )

# # # # #     def construct(self):

# # # # #         self.camera.background_color = "#101014"

# # # # #         GOLD = "#FFD700"
# # # # #         CYAN = "#00D9FF"

# # # # #         R = 2.5

# # # # #         angles = [
# # # # #             PI / 2 - i * TAU / 5
# # # # #             for i in range(5)
# # # # #         ]

# # # # #         V = [
# # # # #             R * np.array([
# # # # #                 np.cos(a),
# # # # #                 np.sin(a),
# # # # #                 0
# # # # #             ])
# # # # #             for a in angles
# # # # #         ]

# # # # #         # --------------------------------
# # # # #         # 1. Define pentagon and diagonals
# # # # #         # --------------------------------

# # # # #         sides = VGroup(*[
# # # # #             Line(V[i], V[(i + 1) % 5])
# # # # #             for i in range(5)
# # # # #         ])

# # # # #         pairs = [
# # # # #             (0, 2),
# # # # #             (2, 4),
# # # # #             (4, 1),
# # # # #             (1, 3),
# # # # #             (3, 0)
# # # # #         ]

# # # # #         diagonals = VGroup(*[
# # # # #             Line(V[i], V[j])
# # # # #             for i, j in pairs
# # # # #         ])

# # # # #         sides.set_stroke(WHITE, 2)
# # # # #         diagonals.set_stroke(GREY_D, 1.5)

# # # # #         # --------------------------------
# # # # #         # 2. Draw pentagon
# # # # #         # --------------------------------

# # # # #         self.play(
# # # # #             Create(sides),
# # # # #             run_time=0.8
# # # # #         )

# # # # #         self.wait(0.3)

# # # # #         # --------------------------------
# # # # #         # 3. Draw diagonals progressively
# # # # #         # --------------------------------

# # # # #         self.play(
# # # # #             LaggedStart(
# # # # #                 *[Create(line) for line in diagonals],
# # # # #                 lag_ratio=0.2
# # # # #             ),
# # # # #             run_time=1.2
# # # # #         )

# # # # #         self.wait(0.4)

# # # # #         # --------------------------------
# # # # #         # 4. Calculate diagonal intersections
# # # # #         # --------------------------------

# # # # #         diagonal_intersections = [[] for _ in pairs]

# # # # #         for i in range(len(pairs)):
# # # # #             for j in range(i + 1, len(pairs)):

# # # # #                 p1 = V[pairs[i][0]][:2]
# # # # #                 p2 = V[pairs[i][1]][:2]

# # # # #                 q1 = V[pairs[j][0]][:2]
# # # # #                 q2 = V[pairs[j][1]][:2]

# # # # #                 intersection = self.line_intersection(
# # # # #                     p1, p2, q1, q2
# # # # #                 )

# # # # #                 if intersection is not None:

# # # # #                     point = np.array([
# # # # #                         intersection[0],
# # # # #                         intersection[1],
# # # # #                         0
# # # # #                     ])

# # # # #                     diagonal_intersections[i].append(point)
# # # # #                     diagonal_intersections[j].append(point)

# # # # #         # --------------------------------
# # # # #         # 5. Show five unique intersections
# # # # #         # --------------------------------

# # # # #         all_points = []

# # # # #         for group in diagonal_intersections:
# # # # #             for point in group:

# # # # #                 if not any(
# # # # #                     np.linalg.norm(point - existing) < 0.001
# # # # #                     for existing in all_points
# # # # #                 ):
# # # # #                     all_points.append(point)

# # # # #         dots = VGroup(*[
# # # # #             Dot(point, radius=0.055, color=WHITE)
# # # # #             for point in all_points
# # # # #         ])

# # # # #         self.play(
# # # # #             FadeIn(dots),
# # # # #             run_time=0.4
# # # # #         )

# # # # #         self.wait(0.6)

# # # # #         # --------------------------------
# # # # #         # 6. Define A, B, C and D
# # # # #         # --------------------------------

# # # # #         A = V[4]       # Upper-left
# # # # #         B = V[0]       # Top
# # # # #         C = V[1]       # Upper-right

# # # # #         # D = intersection of AC and B-V[2]

# # # # #         D_2d = self.line_intersection(
# # # # #             A[:2], C[:2],
# # # # #             B[:2], V[2][:2]
# # # # #         )

# # # # #         D = np.array([
# # # # #             D_2d[0],
# # # # #             D_2d[1],
# # # # #             0
# # # # #         ])

# # # # #         # --------------------------------
# # # # #         # 7. Golden ratio comparisons
# # # # #         # --------------------------------

# # # # #         comparisons = [

# # # # #             # AD / DC
# # # # #             (A, D, GOLD, D, C, CYAN),

# # # # #             # AC / AD
# # # # #             (A, C, GOLD, A, D, CYAN),

# # # # #             # AC / AB
# # # # #             (A, C, GOLD, A, B, CYAN)
# # # # #         ]

# # # # #         # --------------------------------
# # # # #         # 8. Animate comparisons
# # # # #         # --------------------------------

# # # # #         for P1, Q1, color1, P2, Q2, color2 in comparisons:

# # # # #             line1 = self.highlight_line(
# # # # #                 P1, Q1, color1
# # # # #             )

# # # # #             line2 = self.highlight_line(
# # # # #                 P2, Q2, color2
# # # # #             )

# # # # #             # Both highlights appear simultaneously
# # # # #             self.play(
# # # # #                 Create(line1),
# # # # #                 Create(line2),
# # # # #                 run_time=0.5
# # # # #             )

# # # # #             self.wait(0.8)

# # # # #             self.play(
# # # # #                 FadeOut(line1),
# # # # #                 FadeOut(line2),
# # # # #                 run_time=0.2
# # # # #             )

# # # # #         # --------------------------------
# # # # #         # 9. Final fade out
# # # # #         # --------------------------------

# # # # #         self.play(
# # # # #             FadeOut(VGroup(sides, diagonals, dots)),
# # # # #             run_time=0.5
# # # # #         )



# # # # from manim import *
# # # # import numpy as np


# # # # class PentagonGoldenRatio(Scene):

# # # #     # --------------------------------
# # # #     # Line intersection helper
# # # #     # --------------------------------

# # # #     def line_intersection(self, p1, p2, q1, q2):

# # # #         r = p2 - p1
# # # #         s = q2 - q1

# # # #         denominator = r[0] * s[1] - r[1] * s[0]

# # # #         if abs(denominator) < 1e-10:
# # # #             return None

# # # #         qp = q1 - p1

# # # #         t = (
# # # #             qp[0] * s[1] - qp[1] * s[0]
# # # #         ) / denominator

# # # #         return p1 + t * r

# # # #     # --------------------------------
# # # #     # Transparent ratio highlight
# # # #     # --------------------------------

# # # #     def highlight_line(self, P, Q, color):

# # # #         return Line(
# # # #             P, Q,
# # # #             color=color,
# # # #             stroke_width=7,
# # # #             stroke_opacity=0.65
# # # #         )

# # # #     def construct(self):

# # # #         self.camera.background_color = "#101014"

# # # #         GOLD = "#FFD700"
# # # #         CYAN = "#00D9FF"

# # # #         R = 2.5

# # # #         angles = [
# # # #             PI / 2 - i * TAU / 5
# # # #             for i in range(5)
# # # #         ]

# # # #         V = [
# # # #             R * np.array([
# # # #                 np.cos(a),
# # # #                 np.sin(a),
# # # #                 0
# # # #             ])
# # # #             for a in angles
# # # #         ]

# # # #         # --------------------------------
# # # #         # Geometry definitions
# # # #         # --------------------------------

# # # #         sides = VGroup(*[
# # # #             Line(V[i], V[(i + 1) % 5])
# # # #             for i in range(5)
# # # #         ])

# # # #         pairs = [
# # # #             (0, 2),
# # # #             (2, 4),
# # # #             (4, 1),
# # # #             (1, 3),
# # # #             (3, 0)
# # # #         ]

# # # #         diagonals = VGroup(*[
# # # #             Line(V[i], V[j])
# # # #             for i, j in pairs
# # # #         ])

# # # #         sides.set_stroke(WHITE, 2)
# # # #         diagonals.set_stroke(GREY_D, 1.5)

# # # #         # --------------------------------
# # # #         # 1. Draw pentagon
# # # #         # --------------------------------

# # # #         self.play(
# # # #             Create(sides),
# # # #             run_time=0.8
# # # #         )

# # # #         self.wait(0.3)

# # # #         # --------------------------------
# # # #         # 2. Draw diagonals progressively
# # # #         # --------------------------------

# # # #         self.play(
# # # #             LaggedStart(
# # # #                 *[Create(line) for line in diagonals],
# # # #                 lag_ratio=0.2
# # # #             ),
# # # #             run_time=1.2
# # # #         )

# # # #         self.wait(0.3)

# # # #         # --------------------------------
# # # #         # 3. Highlight golden-ratio pairs
# # # #         # --------------------------------

# # # #         for i in range(5):

# # # #             side_highlight = Line(
# # # #                 V[i],
# # # #                 V[(i + 1) % 5],
# # # #                 color=GOLD,
# # # #                 stroke_width=8
# # # #             )

# # # #             diagonal_highlight = Line(
# # # #                 V[i],
# # # #                 V[(i + 2) % 5],
# # # #                 color=CYAN,
# # # #                 stroke_width=8
# # # #             )

# # # #             self.play(
# # # #                 Create(side_highlight),
# # # #                 Create(diagonal_highlight),
# # # #                 run_time=0.25
# # # #             )

# # # #             self.wait(0.25)

# # # #             self.play(
# # # #                 FadeOut(side_highlight),
# # # #                 FadeOut(diagonal_highlight),
# # # #                 run_time=0.2
# # # #             )

# # # #         # --------------------------------
# # # #         # 4. Calculate diagonal intersections
# # # #         # --------------------------------

# # # #         diagonal_intersections = [[] for _ in pairs]

# # # #         for i in range(len(pairs)):
# # # #             for j in range(i + 1, len(pairs)):

# # # #                 p1 = V[pairs[i][0]][:2]
# # # #                 p2 = V[pairs[i][1]][:2]

# # # #                 q1 = V[pairs[j][0]][:2]
# # # #                 q2 = V[pairs[j][1]][:2]

# # # #                 intersection = self.line_intersection(
# # # #                     p1, p2, q1, q2
# # # #                 )

# # # #                 if intersection is not None:

# # # #                     point = np.array([
# # # #                         intersection[0],
# # # #                         intersection[1],
# # # #                         0
# # # #                     ])

# # # #                     diagonal_intersections[i].append(point)
# # # #                     diagonal_intersections[j].append(point)

# # # #         # --------------------------------
# # # #         # 5. Show five unique intersection points
# # # #         # --------------------------------

# # # #         all_points = []

# # # #         for group in diagonal_intersections:
# # # #             for point in group:

# # # #                 if not any(
# # # #                     np.linalg.norm(point - existing) < 0.001
# # # #                     for existing in all_points
# # # #                 ):
# # # #                     all_points.append(point)

# # # #         dots = VGroup(*[
# # # #             Dot(point, radius=0.055, color=WHITE)
# # # #             for point in all_points
# # # #         ])

# # # #         self.play(
# # # #             FadeIn(dots),
# # # #             run_time=0.4
# # # #         )

# # # #         self.wait(0.6)

# # # #         # --------------------------------
# # # #         # 6. Define A, B, C and D
# # # #         # --------------------------------

# # # #         # A = V[4]       # Upper-left
# # # #         # B = V[0]       # Top
# # # #         # C = V[1]       # Upper-right

# # # #         # # D = intersection of AC and B-V[2]

# # # #         # D_2d = self.line_intersection(
# # # #         #     A[:2], C[:2],
# # # #         #     B[:2], V[2][:2]
# # # #         # )

# # # #         # D = np.array([
# # # #         #     D_2d[0],
# # # #         #     D_2d[1],
# # # #         #     0
# # # #         # ])


# # # #         # --------------------------------
# # # #         # 6. Golden ratio comparisons
# # # #         #    for all five sides
# # # #         # --------------------------------

# # # #         for k in range(5):

# # # #             # Rotate the construction around the pentagon
# # # #             A = V[(k - 1) % 5]
# # # #             B = V[k]
# # # #             C = V[(k + 1) % 5]
# # # #             E = V[(k + 2) % 5]

# # # #             # D = intersection of AC and BE
# # # #             D_2d = self.line_intersection(
# # # #                 A[:2], C[:2],
# # # #                 B[:2], E[:2]
# # # #             )

# # # #             D = np.array([
# # # #                 D_2d[0],
# # # #                 D_2d[1],
# # # #                 0
# # # #             ])

# # # #             # Three golden-ratio comparisons
# # # #             comparisons = [

# # # #                 # AD / DC
# # # #                 (A, D, GOLD, D, C, CYAN),

# # # #                 # AC / AD
# # # #                 (A, C, GOLD, A, D, CYAN),

# # # #                 # AC / AB
# # # #                 (A, C, GOLD, A, B, CYAN)
# # # #             ]

# # # #             # Animate all three comparisons
# # # #             for P1, Q1, color1, P2, Q2, color2 in comparisons:

# # # #                 line1 = self.highlight_line(
# # # #                     P1, Q1, color1
# # # #                 )

# # # #                 line2 = self.highlight_line(
# # # #                     P2, Q2, color2
# # # #                 )

# # # #                 self.play(
# # # #                     Create(line1),
# # # #                     Create(line2),
# # # #                     run_time=0.4
# # # #                 )

# # # #                 self.wait(0.6)

# # # #                 self.play(
# # # #                     FadeOut(line1),
# # # #                     FadeOut(line2),
# # # #                     run_time=0.2
# # # #                 )

# # # #         # --------------------------------
# # # #         # 7. Final fade out
# # # #         # --------------------------------

# # # #         self.play(
# # # #             FadeOut(VGroup(sides, diagonals, dots)),
# # # #             run_time=0.5
# # # #         )


# # # #         # --------------------------------
# # # #         # 7. Three golden-ratio comparisons
# # # #         # --------------------------------

# # # #         comparisons = [

# # # #             # AD / DC
# # # #             (A, D, GOLD, D, C, CYAN),

# # # #             # AC / AD
# # # #             (A, C, GOLD, A, D, CYAN),

# # # #             # AC / AB
# # # #             (A, C, GOLD, A, B, CYAN)
# # # #         ]

# # # #         # --------------------------------
# # # #         # 8. Animate ratio comparisons
# # # #         # --------------------------------

# # # #         for P1, Q1, color1, P2, Q2, color2 in comparisons:

# # # #             line1 = self.highlight_line(
# # # #                 P1, Q1, color1
# # # #             )

# # # #             line2 = self.highlight_line(
# # # #                 P2, Q2, color2
# # # #             )

# # # #             # Both appear simultaneously
# # # #             self.play(
# # # #                 Create(line1),
# # # #                 Create(line2),
# # # #                 run_time=0.5
# # # #             )

# # # #             self.wait(0.8)

# # # #             self.play(
# # # #                 FadeOut(line1),
# # # #                 FadeOut(line2),
# # # #                 run_time=0.2
# # # #             )

# # # #         # --------------------------------
# # # #         # 9. Final fade out
# # # #         # --------------------------------

# # # #         self.play(
# # # #             FadeOut(VGroup(sides, diagonals, dots)),
# # # #             run_time=0.5
# # # #         )



# # # from manim import *
# # # import numpy as np


# # # class PentagonGoldenRatio(Scene):

# # #     def line_intersection(self, p1, p2, q1, q2):
# # #         r = p2 - p1
# # #         s = q2 - q1

# # #         denominator = r[0] * s[1] - r[1] * s[0]

# # #         if abs(denominator) < 1e-10:
# # #             return None

# # #         qp = q1 - p1
# # #         t = (qp[0] * s[1] - qp[1] * s[0]) / denominator

# # #         return p1 + t * r

# # #     def highlight_line(self, P, Q, color):
# # #         return Line(
# # #             P, Q,
# # #             color=color,
# # #             stroke_width=7,
# # #             stroke_opacity=0.65
# # #         )

# # #     def construct(self):

# # #         self.camera.background_color = "#101014"

# # #         GOLD = "#FFD700"
# # #         CYAN = "#00D9FF"

# # #         R = 2.5

# # #         angles = [
# # #             PI / 2 - i * TAU / 5
# # #             for i in range(5)
# # #         ]

# # #         V = [
# # #             R * np.array([np.cos(a), np.sin(a), 0])
# # #             for a in angles
# # #         ]

# # #         # 1. Pentagon and diagonals

# # #         sides = VGroup(*[
# # #             Line(V[i], V[(i + 1) % 5])
# # #             for i in range(5)
# # #         ])

# # #         pairs = [
# # #             (0, 2), (2, 4), (4, 1),
# # #             (1, 3), (3, 0)
# # #         ]

# # #         diagonals = VGroup(*[
# # #             Line(V[i], V[j])
# # #             for i, j in pairs
# # #         ])

# # #         sides.set_stroke(WHITE, 2)
# # #         diagonals.set_stroke(GREY_D, 1.5)

# # #         # 2. Draw pentagon

# # #         self.play(Create(sides), run_time=0.5)
# # #         self.wait(0.1)

# # #         # 3. Draw diagonals progressively

# # #         self.play(
# # #             LaggedStart(
# # #                 *[Create(line) for line in diagonals],
# # #                 lag_ratio=0.05
# # #             ),
# # #             run_time=0.8
# # #         )

# # #         self.wait(0.1)

# # #         # 4. Highlight each side and its diagonal

# # #         for i in range(5):

# # #             side_highlight = Line(
# # #                 V[i], V[(i + 1) % 5],
# # #                 color=GOLD,
# # #                 stroke_width=8
# # #             )

# # #             diagonal_highlight = Line(
# # #                 V[i], V[(i + 2) % 5],
# # #                 color=CYAN,
# # #                 stroke_width=8
# # #             )

# # #             self.play(
# # #                 Create(side_highlight),
# # #                 Create(diagonal_highlight),
# # #                 run_time=0.15
# # #             )

# # #             self.wait(0.10)

# # #             self.play(
# # #                 FadeOut(side_highlight),
# # #                 FadeOut(diagonal_highlight),
# # #                 run_time=0.10
# # #             )

# # #         # 5. Calculate all diagonal intersections

# # #         diagonal_intersections = [[] for _ in pairs]

# # #         for i in range(len(pairs)):
# # #             for j in range(i + 1, len(pairs)):

# # #                 p1 = V[pairs[i][0]][:2]
# # #                 p2 = V[pairs[i][1]][:2]

# # #                 q1 = V[pairs[j][0]][:2]
# # #                 q2 = V[pairs[j][1]][:2]

# # #                 intersection = self.line_intersection(
# # #                     p1, p2, q1, q2
# # #                 )

# # #                 if intersection is not None:

# # #                     point = np.array([
# # #                         intersection[0],
# # #                         intersection[1],
# # #                         0
# # #                     ])

# # #                     diagonal_intersections[i].append(point)
# # #                     diagonal_intersections[j].append(point)

# # #         # 6. Show five unique intersection points

# # #         all_points = []

# # #         for group in diagonal_intersections:
# # #             for point in group:

# # #                 if not any(
# # #                     np.linalg.norm(point - existing) < 0.001
# # #                     for existing in all_points
# # #                 ):
# # #                     all_points.append(point)

# # #         dots = VGroup(*[
# # #             Dot(point, radius=0.055, color=WHITE)
# # #             for point in all_points
# # #         ])

# # #         self.play(FadeIn(dots), run_time=0.25)
# # #         self.wait(0.2)

# # #         # 7. Golden-ratio comparisons for all five sides

# # #         for k in range(5):

# # #             A = V[(k - 1) % 5]
# # #             B = V[k]
# # #             C = V[(k + 1) % 5]
# # #             E = V[(k + 2) % 5]

# # #             # D is the intersection of AC and BE

# # #             D_2d = self.line_intersection(
# # #                 A[:2], C[:2],
# # #                 B[:2], E[:2]
# # #             )

# # #             D = np.array([
# # #                 D_2d[0],
# # #                 D_2d[1],
# # #                 0
# # #             ])

# # #             comparisons = [

# # #                 # AD / DC
# # #                 (A, D, GOLD, D, C, CYAN),

# # #                 # AC / AD
# # #                 (A, C, GOLD, A, D, CYAN),

# # #                 # AC / AB
# # #                 (A, C, GOLD, A, B, CYAN)
# # #             ]

# # #             for P1, Q1, color1, P2, Q2, color2 in comparisons:

# # #                 line1 = self.highlight_line(P1, Q1, color1)
# # #                 line2 = self.highlight_line(P2, Q2, color2)

# # #                 self.play(
# # #                     Create(line1),
# # #                     Create(line2),
# # #                     run_time=0.18
# # #                 )

# # #                 self.wait(0.20)

# # #                 self.play(
# # #                     FadeOut(line1),
# # #                     FadeOut(line2),
# # #                     run_time=0.12
# # #                 )

# # #         # # # 8. Final fade-out

# # #         # # self.play(
# # #         # #     FadeOut(sides),
# # #         # #     FadeOut(diagonals),
# # #         # #     FadeOut(dots),
# # #         # #     run_time=0.3
# # #         # # )

       
# # #         # # 8. Final outer circle and shimmering pentagon

# # #         # # Create circumcircle slightly outside the pentagon
# # #         # outer_circle = Circle(
# # #         #         radius=R,
# # #         #         color=GOLD,
# # #         #         stroke_width=2.5
# # #         #     )

# # #         # # Fade out diagonals and intersection points
# # #         # self.play(
# # #         #     FadeOut(diagonals),
# # #         #     FadeOut(dots),
# # #         #     run_time=0.3
# # #         # )

# # #         # # Draw outer circle
# # #         # self.play(
# # #         #     Create(outer_circle),
# # #         #     run_time=0.6
# # #         # )

# # #         # # Initial golden glow
# # #         # self.play(
# # #         #     sides.animate.set_stroke(
# # #         #         color=GOLD,
# # #         #         width=4,
# # #         #         opacity=1
# # #         #     ),
# # #         #     run_time=0.25
# # #         # )

# # #         # # Shimmer effect
# # #         # for _ in range(3):

# # #         #     self.play(
# # #         #         sides.animate.set_stroke(
# # #         #             color=WHITE,
# # #         #             width=2.5,
# # #         #             opacity=0.7
# # #         #         ),
# # #         #         outer_circle.animate.set_stroke(
# # #         #             color=WHITE,
# # #         #             width=2,
# # #         #             opacity=0.6
# # #         #         ),
# # #         #         run_time=0.18
# # #         #     )

# # #         #     self.play(
# # #         #         sides.animate.set_stroke(
# # #         #             color=GOLD,
# # #         #             width=4,
# # #         #             opacity=1
# # #         #         ),
# # #         #         outer_circle.animate.set_stroke(
# # #         #             color=GOLD,
# # #         #             width=3,
# # #         #             opacity=1
# # #         #         ),
# # #         #         run_time=0.22
# # #         #     )

# # #         # # Final bright appearance
# # #         # self.play(
# # #         #     sides.animate.set_stroke(WHITE, width=3, opacity=1),
# # #         #     outer_circle.animate.set_stroke(GOLD, width=3, opacity=1),
# # #         #     run_time=0.25
# # #         # )

# # #         # self.wait(0.3)

# # #         # # Fade everything
# # #         # self.play(
# # #         #     FadeOut(sides),
# # #         #     FadeOut(outer_circle),
# # #         #     run_time=0.4
# # #         # )

# # #         # --------------------------------
# # #         # Final: Circumcircle + independent shimmer
# # #         # --------------------------------

# # #         # Remove diagonals and intersection points
# # #         self.play(
# # #             FadeOut(diagonals),
# # #             FadeOut(dots),
# # #             run_time=0.3
# # #         )

# # #         # Circumcircle passing exactly through all vertices
# # #         outer_circle = Circle(
# # #             radius=R,
# # #             color="#FFD700",
# # #             stroke_width=3
# # #         )

# # #         self.play(
# # #             Create(outer_circle),
# # #             run_time=0.5
# # #         )

# # #         # Independent shimmer clocks
# # #         pentagon_clock = {"t": 0}
# # #         circle_clock = {"t": 0}

# # #         # Pentagon: faster cyan-white shimmer
# # #         def shimmer_pentagon(mob, dt):

# # #             pentagon_clock["t"] += dt
# # #             t = pentagon_clock["t"]

# # #             pulse = (np.sin(TAU * 1.5 * t) + 1) / 2

# # #             color = interpolate_color(
# # #                 "#00D9FF",
# # #                 "#FFFFFF",
# # #                 pulse
# # #             )

# # #             mob.set_stroke(
# # #                 color=color,
# # #                 width=2.5 + 2.5 * pulse,
# # #                 opacity=0.55 + 0.45 * pulse
# # #             )


# # #         # Circle: slower gold-magenta shimmer
# # #         def shimmer_circle(mob, dt):

# # #             circle_clock["t"] += dt
# # #             t = circle_clock["t"]

# # #             pulse = (np.sin(TAU * 0.8 * t) + 1) / 2

# # #             color = interpolate_color(
# # #                 "#FFD700",
# # #                 "#FF4FD8",
# # #                 pulse
# # #             )

# # #             mob.set_stroke(
# # #                 color=color,
# # #                 width=2 + 2.5 * pulse,
# # #                 opacity=0.55 + 0.45 * pulse
# # #             )


# # #         # Start independent shimmer
# # #         sides.add_updater(shimmer_pentagon)
# # #         outer_circle.add_updater(shimmer_circle)

# # #         # Five-second final sequence
# # #         self.wait(5)

# # #         # Stop shimmer
# # #         sides.remove_updater(shimmer_pentagon)
# # #         outer_circle.remove_updater(shimmer_circle)

# # #         # Final appearance
# # #         self.play(
# # #             sides.animate.set_stroke(
# # #                 "#00D9FF", width=3, opacity=1
# # #             ),
# # #             outer_circle.animate.set_stroke(
# # #                 "#FFD700", width=3, opacity=1
# # #             ),
# # #             run_time=0.1
# # #         )



# # from manim import *
# # import numpy as np


# # class PentagonGoldenRatio(Scene):

# #     # --------------------------------
# #     # Line intersection helper
# #     # --------------------------------

# #     def line_intersection(self, p1, p2, q1, q2):

# #         r = p2 - p1
# #         s = q2 - q1

# #         denominator = r[0] * s[1] - r[1] * s[0]

# #         if abs(denominator) < 1e-10:
# #             return None

# #         qp = q1 - p1

# #         t = (
# #             qp[0] * s[1] - qp[1] * s[0]
# #         ) / denominator

# #         return p1 + t * r

# #     # --------------------------------
# #     # Transparent ratio highlight
# #     # --------------------------------

# #     def highlight_line(self, P, Q, color):

# #         return Line(
# #             P, Q,
# #             color=color,
# #             stroke_width=7,
# #             stroke_opacity=0.65
# #         )

# #     # --------------------------------
# #     # Main animation
# #     # --------------------------------

# #     def construct(self):

# #         self.camera.background_color = "#101014"

# #         GOLD = "#FFD700"
# #         CYAN = "#00D9FF"

# #         R = 2.5

# #         # --------------------------------
# #         # 1. Define pentagon vertices
# #         # --------------------------------

# #         angles = [
# #             PI / 2 - i * TAU / 5
# #             for i in range(5)
# #         ]

# #         V = [
# #             R * np.array([
# #                 np.cos(a),
# #                 np.sin(a),
# #                 0
# #             ])
# #             for a in angles
# #         ]

# #         # --------------------------------
# #         # 2. Define pentagon sides
# #         # --------------------------------

# #         sides = VGroup(*[
# #             Line(
# #                 V[i],
# #                 V[(i + 1) % 5]
# #             )
# #             for i in range(5)
# #         ])

# #         # --------------------------------
# #         # 3. Define pentagon diagonals
# #         # --------------------------------

# #         pairs = [
# #             (0, 2),
# #             (2, 4),
# #             (4, 1),
# #             (1, 3),
# #             (3, 0)
# #         ]

# #         diagonals = VGroup(*[
# #             Line(V[i], V[j])
# #             for i, j in pairs
# #         ])

# #         sides.set_stroke(WHITE, 2)
# #         diagonals.set_stroke(GREY_D, 1.5)

# #         # --------------------------------
# #         # 4. Draw pentagon
# #         # --------------------------------

# #         self.play(
# #             Create(sides),
# #             run_time=0.5
# #         )

# #         self.wait(0.1)

# #         # --------------------------------
# #         # 5. Draw diagonals progressively
# #         # --------------------------------

# #         self.play(
# #             LaggedStart(
# #                 *[
# #                     Create(line)
# #                     for line in diagonals
# #                 ],
# #                 lag_ratio=0.05
# #             ),
# #             run_time=0.8
# #         )

# #         self.wait(0.1)

# #         # --------------------------------
# #         # 6. Highlight each side and diagonal
# #         # --------------------------------

# #         for i in range(5):

# #             side_highlight = Line(
# #                 V[i],
# #                 V[(i + 1) % 5],
# #                 color=GOLD,
# #                 stroke_width=8
# #             )

# #             diagonal_highlight = Line(
# #                 V[i],
# #                 V[(i + 2) % 5],
# #                 color=CYAN,
# #                 stroke_width=8
# #             )

# #             self.play(
# #                 Create(side_highlight),
# #                 Create(diagonal_highlight),
# #                 run_time=0.15
# #             )

# #             self.wait(0.10)

# #             self.play(
# #                 FadeOut(side_highlight),
# #                 FadeOut(diagonal_highlight),
# #                 run_time=0.10
# #             )

# #         # --------------------------------
# #         # 7. Calculate all diagonal intersections
# #         # --------------------------------

# #         diagonal_intersections = [
# #             [] for _ in pairs
# #         ]

# #         for i in range(len(pairs)):

# #             for j in range(i + 1, len(pairs)):

# #                 p1 = V[pairs[i][0]][:2]
# #                 p2 = V[pairs[i][1]][:2]

# #                 q1 = V[pairs[j][0]][:2]
# #                 q2 = V[pairs[j][1]][:2]

# #                 intersection = self.line_intersection(
# #                     p1, p2,
# #                     q1, q2
# #                 )

# #                 if intersection is not None:

# #                     point = np.array([
# #                         intersection[0],
# #                         intersection[1],
# #                         0
# #                     ])

# #                     diagonal_intersections[i].append(point)
# #                     diagonal_intersections[j].append(point)

# #         # --------------------------------
# #         # 8. Collect five unique intersections
# #         # --------------------------------

# #         all_points = []

# #         for group in diagonal_intersections:

# #             for point in group:

# #                 if not any(
# #                     np.linalg.norm(
# #                         point - existing
# #                     ) < 0.001
# #                     for existing in all_points
# #                 ):

# #                     all_points.append(point)

# #         dots = VGroup(*[
# #             Dot(
# #                 point,
# #                 radius=0.055,
# #                 color=WHITE
# #             )
# #             for point in all_points
# #         ])

# #         self.play(
# #             FadeIn(dots),
# #             run_time=0.25
# #         )

# #         self.wait(0.2)

# #         # --------------------------------
# #         # 9. Golden-ratio comparisons
# #         #    for all five sides
# #         # --------------------------------

# #         for k in range(5):

# #             # Rotate the construction around
# #             # the five vertices

# #             A = V[(k - 1) % 5]
# #             B = V[k]
# #             C = V[(k + 1) % 5]
# #             E = V[(k + 2) % 5]

# #             # D = intersection of AC and BE

# #             D_2d = self.line_intersection(
# #                 A[:2], C[:2],
# #                 B[:2], E[:2]
# #             )

# #             D = np.array([
# #                 D_2d[0],
# #                 D_2d[1],
# #                 0
# #             ])

# #             # Three golden-ratio comparisons

# #             comparisons = [

# #                 # AD / DC
# #                 (A, D, GOLD, D, C, CYAN),

# #                 # AC / AD
# #                 (A, C, GOLD, A, D, CYAN),

# #                 # AC / AB
# #                 (A, C, GOLD, A, B, CYAN)
# #             ]

# #             # Animate all three comparisons

# #             for P1, Q1, color1, P2, Q2, color2 in comparisons:

# #                 line1 = self.highlight_line(
# #                     P1, Q1, color1
# #                 )

# #                 line2 = self.highlight_line(
# #                     P2, Q2, color2
# #                 )

# #                 self.play(
# #                     Create(line1),
# #                     Create(line2),
# #                     run_time=0.18
# #                 )

# #                 self.wait(0.20)

# #                 self.play(
# #                     FadeOut(line1),
# #                     FadeOut(line2),
# #                     run_time=0.12
# #                 )

# #         # --------------------------------
# #         # 10. Remove diagonals and intersections
# #         # --------------------------------

# #         self.play(
# #             FadeOut(diagonals),
# #             FadeOut(dots),
# #             run_time=0.3
# #         )

# #         # --------------------------------
# #         # 11. Draw exact circumcircle
# #         # --------------------------------

# #         outer_circle = Circle(
# #             radius=R,
# #             color=GOLD,
# #             stroke_width=3
# #         )

# #         self.play(
# #             Create(outer_circle),
# #             run_time=0.5
# #         )

# #         # --------------------------------
# #         # 12. Independent shimmer clocks
# #         # --------------------------------

# #         pentagon_clock = {"t": 0}
# #         circle_clock = {"t": 0}

# #         # Pentagon: faster cyan-white shimmer

# #         def shimmer_pentagon(mob, dt):

# #             pentagon_clock["t"] += dt
# #             t = pentagon_clock["t"]

# #             pulse = (
# #                 np.sin(TAU * 1.5 * t) + 1
# #             ) / 2

# #             # color = interpolate_color(
# #             #     "#00D9FF",
# #             #     "#FFFFFF",
# #             #     pulse
# #             # )
# #             color = interpolate_color(
# #                 ManimColor("#00D9FF"),
# #                 ManimColor("#FFFFFF"),
# #                 pulse
# #             )

# #             mob.set_stroke(
# #                 color=color,
# #                 width=2.5 + 2.5 * pulse,
# #                 opacity=0.55 + 0.45 * pulse
# #             )

# #         # Circle: slower gold-magenta shimmer

# #         def shimmer_circle(mob, dt):

# #             circle_clock["t"] += dt
# #             t = circle_clock["t"]

# #             pulse = (
# #                 np.sin(TAU * 0.8 * t) + 1
# #             ) / 2

# #             color = interpolate_color(
# #                 "#FFD700",
# #                 "#FF4FD8",
# #                 pulse
# #             )

# #             mob.set_stroke(
# #                 color=color,
# #                 width=2 + 2.5 * pulse,
# #                 opacity=0.55 + 0.45 * pulse
# #             )

# #         # --------------------------------
# #         # 13. Start independent shimmer
# #         # --------------------------------

# #         sides.add_updater(shimmer_pentagon)
# #         outer_circle.add_updater(shimmer_circle)

# #         # Five-second final sequence,
# #         # including the final 0.1-second animation

# #         self.wait(4.9)

# #         # --------------------------------
# #         # 14. Stop shimmer and set final colors
# #         # --------------------------------

# #         sides.remove_updater(shimmer_pentagon)
# #         outer_circle.remove_updater(shimmer_circle)

# #         self.play(
# #             sides.animate.set_stroke(
# #                 "#00D9FF",
# #                 width=3,
# #                 opacity=1
# #             ),
# #             outer_circle.animate.set_stroke(
# #                 "#FFD700",
# #                 width=3,
# #                 opacity=1
# #             ),
# #             run_time=0.1
# #         )

# #         self.wait(0.2)


# from manim import *
# import numpy as np


# class PentagonGoldenRatio(Scene):

#     # --------------------------------
#     # Line intersection helper
#     # --------------------------------

#     def line_intersection(self, p1, p2, q1, q2):

#         r = p2 - p1
#         s = q2 - q1

#         denominator = r[0] * s[1] - r[1] * s[0]

#         if abs(denominator) < 1e-10:
#             return None

#         qp = q1 - p1

#         t = (
#             qp[0] * s[1] - qp[1] * s[0]
#         ) / denominator

#         return p1 + t * r

#     # --------------------------------
#     # Transparent ratio highlight
#     # --------------------------------

#     def highlight_line(self, P, Q, color):

#         return Line(
#             P, Q,
#             color=color,
#             stroke_width=7,
#             stroke_opacity=0.65
#         )

#     # --------------------------------
#     # Main animation
#     # --------------------------------

#     def construct(self):

#         self.camera.background_color = "#101014"

#         GOLD = "#FFD700"
#         CYAN = "#00D9FF"

#         R = 2.5

#         # --------------------------------
#         # 1. Define pentagon vertices
#         # --------------------------------

#         angles = [
#             PI / 2 - i * TAU / 5
#             for i in range(5)
#         ]

#         V = [
#             R * np.array([
#                 np.cos(a),
#                 np.sin(a),
#                 0
#             ])
#             for a in angles
#         ]

#         # --------------------------------
#         # 2. Define pentagon sides
#         # --------------------------------

#         sides = VGroup(*[
#             Line(
#                 V[i],
#                 V[(i + 1) % 5]
#             )
#             for i in range(5)
#         ])

#         # --------------------------------
#         # 3. Define pentagon diagonals
#         # --------------------------------

#         pairs = [
#             (0, 2),
#             (2, 4),
#             (4, 1),
#             (1, 3),
#             (3, 0)
#         ]

#         diagonals = VGroup(*[
#             Line(V[i], V[j])
#             for i, j in pairs
#         ])

#         sides.set_stroke(WHITE, 2)
#         diagonals.set_stroke(GREY_D, 1.5)

#         # --------------------------------
#         # 4. Draw pentagon
#         # --------------------------------

#         self.play(
#             Create(sides),
#             run_time=0.5
#         )

#         self.wait(0.1)

#         # --------------------------------
#         # 5. Draw diagonals progressively
#         # --------------------------------

#         self.play(
#             LaggedStart(
#                 *[
#                     Create(line)
#                     for line in diagonals
#                 ],
#                 lag_ratio=0.05
#             ),
#             run_time=0.8
#         )

#         self.wait(0.1)

#         # --------------------------------
#         # 6. Highlight each side and diagonal
#         # --------------------------------

#         for i in range(5):

#             side_highlight = Line(
#                 V[i],
#                 V[(i + 1) % 5],
#                 color=GOLD,
#                 stroke_width=8
#             )

#             diagonal_highlight = Line(
#                 V[i],
#                 V[(i + 2) % 5],
#                 color=CYAN,
#                 stroke_width=8
#             )

#             self.play(
#                 Create(side_highlight),
#                 Create(diagonal_highlight),
#                 run_time=0.15
#             )

#             self.wait(0.10)

#             self.play(
#                 FadeOut(side_highlight),
#                 FadeOut(diagonal_highlight),
#                 run_time=0.10
#             )

#         # --------------------------------
#         # 7. Calculate all diagonal intersections
#         # --------------------------------

#         diagonal_intersections = [
#             [] for _ in pairs
#         ]

#         for i in range(len(pairs)):

#             for j in range(i + 1, len(pairs)):

#                 p1 = V[pairs[i][0]][:2]
#                 p2 = V[pairs[i][1]][:2]

#                 q1 = V[pairs[j][0]][:2]
#                 q2 = V[pairs[j][1]][:2]

#                 intersection = self.line_intersection(
#                     p1, p2,
#                     q1, q2
#                 )

#                 if intersection is not None:

#                     point = np.array([
#                         intersection[0],
#                         intersection[1],
#                         0
#                     ])

#                     diagonal_intersections[i].append(point)
#                     diagonal_intersections[j].append(point)

#         # --------------------------------
#         # 8. Collect five unique intersections
#         # --------------------------------

#         all_points = []

#         for group in diagonal_intersections:

#             for point in group:

#                 if not any(
#                     np.linalg.norm(
#                         point - existing
#                     ) < 0.001
#                     for existing in all_points
#                 ):

#                     all_points.append(point)

#         dots = VGroup(*[
#             Dot(
#                 point,
#                 radius=0.055,
#                 color=WHITE
#             )
#             for point in all_points
#         ])

#         self.play(
#             FadeIn(dots),
#             run_time=0.25
#         )

#         self.wait(0.2)

#         # --------------------------------
#         # 9. Golden-ratio comparisons
#         #    for all five sides
#         # --------------------------------

#         for k in range(5):

#             A = V[(k - 1) % 5]
#             B = V[k]
#             C = V[(k + 1) % 5]
#             E = V[(k + 2) % 5]

#             # D = intersection of AC and BE

#             D_2d = self.line_intersection(
#                 A[:2], C[:2],
#                 B[:2], E[:2]
#             )

#             D = np.array([
#                 D_2d[0],
#                 D_2d[1],
#                 0
#             ])

#             # Three golden-ratio comparisons

#             comparisons = [

#                 # AD / DC
#                 (A, D, GOLD, D, C, CYAN),

#                 # AC / AD
#                 (A, C, GOLD, A, D, CYAN),

#                 # AC / AB
#                 (A, C, GOLD, A, B, CYAN)
#             ]

#             for P1, Q1, color1, P2, Q2, color2 in comparisons:

#                 line1 = self.highlight_line(
#                     P1, Q1, color1
#                 )

#                 line2 = self.highlight_line(
#                     P2, Q2, color2
#                 )

#                 self.play(
#                     Create(line1),
#                     Create(line2),
#                     run_time=0.18
#                 )

#                 self.wait(0.20)

#                 self.play(
#                     FadeOut(line1),
#                     FadeOut(line2),
#                     run_time=0.12
#                 )

#         # --------------------------------
#         # 10. Remove diagonals and intersections
#         # --------------------------------

#         self.play(
#             FadeOut(diagonals),
#             FadeOut(dots),
#             run_time=0.3
#         )

#         # --------------------------------
#         # 11. Draw exact circumcircle
#         # --------------------------------

#         outer_circle = Circle(
#             radius=R,
#             color=GOLD,
#             stroke_width=3
#         )

#         self.play(
#             Create(outer_circle),
#             run_time=0.5
#         )

#         # --------------------------------
#         # 12. Independent shimmer clocks
#         # --------------------------------

#         pentagon_clock = {"t": 0}
#         circle_clock = {"t": 0}

#         # Convert colours once
#         PENTAGON_COLOR_1 = ManimColor("#00D9FF")
#         PENTAGON_COLOR_2 = ManimColor("#FFFFFF")

#         CIRCLE_COLOR_1 = ManimColor("#FFD700")
#         CIRCLE_COLOR_2 = ManimColor("#FF4FD8")

#         # --------------------------------
#         # 13. Pentagon: cyan-white shimmer
#         # --------------------------------

#         def shimmer_pentagon(mob, dt):

#             pentagon_clock["t"] += dt
#             t = pentagon_clock["t"]

#             pulse = (
#                 np.sin(TAU * 1.5 * t) + 1
#             ) / 2

#             color = interpolate_color(
#                 PENTAGON_COLOR_1,
#                 PENTAGON_COLOR_2,
#                 pulse
#             )

#             mob.set_stroke(
#                 color=color,
#                 width=2.5 + 2.5 * pulse,
#                 opacity=0.55 + 0.45 * pulse
#             )

#         # --------------------------------
#         # 14. Circle: gold-magenta shimmer
#         # --------------------------------

#         def shimmer_circle(mob, dt):

#             circle_clock["t"] += dt
#             t = circle_clock["t"]

#             pulse = (
#                 np.sin(TAU * 0.8 * t) + 1
#             ) / 2

#             color = interpolate_color(
#                 CIRCLE_COLOR_1,
#                 CIRCLE_COLOR_2,
#                 pulse
#             )

#             mob.set_stroke(
#                 color=color,
#                 width=2 + 2.5 * pulse,
#                 opacity=0.55 + 0.45 * pulse
#             )

#         # --------------------------------
#         # 15. Start independent shimmer
#         # --------------------------------

#         sides.add_updater(shimmer_pentagon)
#         outer_circle.add_updater(shimmer_circle)

#         # Five-second final sequence

#         self.wait(4.9)

#         # --------------------------------
#         # 16. Stop shimmer and set final colours
#         # --------------------------------

#         sides.remove_updater(shimmer_pentagon)
#         outer_circle.remove_updater(shimmer_circle)

#         self.play(
#             sides.animate.set_stroke(
#                 CYAN,
#                 width=3,
#                 opacity=1
#             ),
#             outer_circle.animate.set_stroke(
#                 GOLD,
#                 width=3,
#                 opacity=1
#             ),
#             run_time=0.1
#         )

#         self.wait(0.2)



from manim import *
import numpy as np

# --------------------------------
# Square video configuration
# --------------------------------

config.pixel_width = 720
config.pixel_height = 720
config.frame_width = 8
config.frame_height = 8
config.frame_rate = 12


class PentagonGoldenRatio(Scene):

    def line_intersection(self, p1, p2, q1, q2):

        r = p2 - p1
        s = q2 - q1

        denominator = r[0] * s[1] - r[1] * s[0]

        if abs(denominator) < 1e-10:
            return None

        qp = q1 - p1
        t = (qp[0] * s[1] - qp[1] * s[0]) / denominator

        return p1 + t * r

    def highlight_line(self, P, Q, color):

        return Line(
            P, Q,
            color=color,
            stroke_width=7,
            stroke_opacity=0.75
        )

    def construct(self):

        self.camera.background_color = "#101014"

        GOLD = "#FFD700"
        CYAN = "#00D9FF"

        R = 2.5

        # --------------------------------
        # 1. Pentagon vertices
        # --------------------------------

        angles = [
            PI / 2 - i * TAU / 5
            for i in range(5)
        ]

        V = [
            R * np.array([np.cos(a), np.sin(a), 0])
            for a in angles
        ]

        # --------------------------------
        # 2. Pentagon sides
        # --------------------------------

        sides = VGroup(*[
            Line(V[i], V[(i + 1) % 5])
            for i in range(5)
        ])

        sides.set_stroke(WHITE, 2)

        # --------------------------------
        # 3. Pentagon diagonals
        # --------------------------------

        pairs = [
            (0, 2),
            (2, 4),
            (4, 1),
            (1, 3),
            (3, 0)
        ]

        diagonals = VGroup(*[
            Line(V[i], V[j])
            for i, j in pairs
        ])

        diagonals.set_stroke(GREY_D, 1.5)

        # --------------------------------
        # 4. Draw pentagon
        # --------------------------------

        self.play(Create(sides), run_time=0.15)

        # --------------------------------
        # 5. Draw diagonals
        # --------------------------------

        self.play(
            LaggedStart(
                *[Create(line) for line in diagonals],
                lag_ratio=0.05
            ),
            run_time=0.25
        )

        # --------------------------------
        # 6. Highlight all five side-diagonal pairs
        # --------------------------------

        for i in range(5):

            side_highlight = Line(
                V[i],
                V[(i + 1) % 5],
                color=GOLD,
                stroke_width=8
            )

            diagonal_highlight = Line(
                V[i],
                V[(i + 2) % 5],
                color=CYAN,
                stroke_width=8
            )

            self.play(
                Create(side_highlight),
                Create(diagonal_highlight),
                run_time=0.06
            )

            self.play(
                FadeOut(side_highlight),
                FadeOut(diagonal_highlight),
                run_time=0.06
            )

        # --------------------------------
        # 7. Calculate diagonal intersections
        # --------------------------------

        diagonal_intersections = [
            [] for _ in pairs
        ]

        for i in range(len(pairs)):
            for j in range(i + 1, len(pairs)):

                p1 = V[pairs[i][0]][:2]
                p2 = V[pairs[i][1]][:2]

                q1 = V[pairs[j][0]][:2]
                q2 = V[pairs[j][1]][:2]

                intersection = self.line_intersection(
                    p1, p2, q1, q2
                )

                if intersection is not None:

                    point = np.array([
                        intersection[0],
                        intersection[1],
                        0
                    ])

                    diagonal_intersections[i].append(point)
                    diagonal_intersections[j].append(point)

        # --------------------------------
        # 8. Show five unique intersections
        # --------------------------------

        all_points = []

        for group in diagonal_intersections:
            for point in group:

                if not any(
                    np.linalg.norm(point - existing) < 0.001
                    for existing in all_points
                ):
                    all_points.append(point)

        dots = VGroup(*[
            Dot(point, radius=0.055, color=WHITE)
            for point in all_points
        ])

        self.play(FadeIn(dots), run_time=0.08)

        # --------------------------------
        # 9. Golden-ratio comparisons
        #    Three comparisons for each side
        # --------------------------------

        for k in range(5):

            A = V[(k - 1) % 5]
            B = V[k]
            C = V[(k + 1) % 5]
            E = V[(k + 2) % 5]

            # Intersection of AC and BE
            D_2d = self.line_intersection(
                A[:2], C[:2],
                B[:2], E[:2]
            )

            D = np.array([D_2d[0], D_2d[1], 0])

            comparisons = [

                # AD / DC
                (A, D, GOLD, D, C, CYAN),

                # AC / AD
                (A, C, GOLD, A, D, CYAN),

                # AC / AB
                (A, C, GOLD, A, B, CYAN)
            ]

            for P1, Q1, color1, P2, Q2, color2 in comparisons:

                line1 = self.highlight_line(P1, Q1, color1)
                line2 = self.highlight_line(P2, Q2, color2)

                self.play(
                    Create(line1),
                    Create(line2),
                    run_time=0.06
                )

                self.play(
                    FadeOut(line1),
                    FadeOut(line2),
                    run_time=0.06
                )

        # --------------------------------
        # 10. Remove diagonals and dots
        # --------------------------------

        self.play(
            # FadeOut(diagonals),
            FadeOut(dots),
            run_time=0.08
        )

        # --------------------------------
        # 11. Draw exact circumcircle
        # --------------------------------

        outer_circle = Circle(
            radius=R,
            color=GOLD,
            stroke_width=3
        )

        self.play(
            Create(outer_circle),
            run_time=0.15
        )

        # --------------------------------
        # 12. Shimmer colours
        # --------------------------------

        pentagon_clock = {"t": 0}
        circle_clock = {"t": 0}

        P1 = ManimColor("#00D9FF")
        P2 = ManimColor("#FFFFFF")

        C1 = ManimColor("#FFD700")
        C2 = ManimColor("#FFB04F")

        # --------------------------------
        # 13. Pentagon shimmer
        # --------------------------------

        def shimmer_pentagon(mob, dt):

            pentagon_clock["t"] += dt

            pulse = (
                np.sin(TAU * 1.5 * pentagon_clock["t"]) + 1
            ) / 2

            color = interpolate_color(P1, P2, pulse)

            mob.set_stroke(
                color=color,
                width=2.5 + 2.5 * pulse,
                opacity=0.55 + 0.45 * pulse
            )

        # --------------------------------
        # 14. Circle shimmer
        # --------------------------------

        def shimmer_circle(mob, dt):

            circle_clock["t"] += dt

            pulse = (
                np.sin(TAU * 0.8 * circle_clock["t"]) + 1
            ) / 2

            color = interpolate_color(C1, C2, pulse)

            mob.set_stroke(
                color=color,
                width=2 + 2.5 * pulse,
                opacity=0.55 + 0.45 * pulse
            )

        # --------------------------------
        # 15. Final shimmer
        # --------------------------------

        sides.add_updater(shimmer_pentagon)
        outer_circle.add_updater(shimmer_circle)

        self.wait(0.4)

        sides.remove_updater(shimmer_pentagon)
        outer_circle.remove_updater(shimmer_circle)

        # Final appearance
        self.play(
            sides.animate.set_stroke(
                CYAN, width=3, opacity=1
            ),
            outer_circle.animate.set_stroke(
                GOLD, width=3, opacity=1
            ),
            run_time=0.06
        )
