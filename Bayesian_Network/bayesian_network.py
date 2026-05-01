# Simple Bayesian Network Example
# Rain -> Wet Grass

# Name: Tanvi Gajula
# Roll Number: SE24UCSE025

# Probabilities

# P(Rain)
P_Rain = 0.2

# P(WetGrass | Rain)
P_WetGrass_given_Rain = 0.9

# P(WetGrass | No Rain)
P_WetGrass_given_NoRain = 0.2


def calculate_wet_grass():
    # Total probability
    P_WetGrass = (
        P_Rain * P_WetGrass_given_Rain +
        (1 - P_Rain) * P_WetGrass_given_NoRain
    )
    return P_WetGrass


def bayes_theorem():
    # P(Rain | WetGrass)

    P_WetGrass = calculate_wet_grass()

    P_Rain_given_WetGrass = (
        P_WetGrass_given_Rain * P_Rain
    ) / P_WetGrass

    return P_Rain_given_WetGrass


def main():
    print("Bayesian Network Example: Rain -> Wet Grass\n")

    P_WG = calculate_wet_grass()
    print("P(Wet Grass) =", round(P_WG, 3))

    P_R_given_WG = bayes_theorem()
    print("P(Rain | Wet Grass) =", round(P_R_given_WG, 3))


if __name__ == "__main__":
    main()
