# Eligibility-Criteria

Question Explanation:

Input: 72 65 51

Output: True

The program is designed to determine if a student meets certain eligibility criteria based on their marks in Maths (M), Physics (P), and Chemistry (C). The criteria are:

M >= 60 and P >= 50 and C >= 45 and the sum of M, P, and C is >= 180.

The sum of M and P is >= 120 or the sum of C and P is >= 110.

Logical Approach:

Read Input:

Read the marks in Maths (M), Physics (P), and Chemistry (C).

Check Eligibility Conditions:

Check if the first condition is met: M >= 60 and P >= 50 and C >= 45 and M + P + C >= 180.

Check if the second condition is met: M + P >= 120 or C + P >= 110.

Use boolean expressions to evaluate these conditions.

Output:

If any of the conditions are satisfied, print True.

Otherwise, print False.

Example for Clarity:

If the given marks are M = 72, P = 65, and C = 51:

The first condition is met as M, P, and C are greater than 60, 50, and 45, respectively, and their sum is 188, which is greater than 180.

The second condition is also met as M + P is 137 and C + P is 116, both of which are greater than the required 120 and 110.

The output should be True.
