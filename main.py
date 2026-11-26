#!/usr/bin/env python3
"""make.fun bounty entry: One-Star Review of Something Essential.

A furious one-star review of the one thing nobody can live without:
toilet paper. Or Wi-Fi. The jury is still out.
"""

LINE = (
    "One star for Wi-Fi. It worked perfectly all week, then died "
    "for exactly the forty seconds I needed it most — during the "
    "job interview, in front of everyone, while I smiled like that was normal. "
    "Would not recommend this router to my worst enemy."
)


def review():
    """Return the one-line one-star review."""
    return LINE


def main():
    print(review())


if __name__ == "__main__":
    main()
