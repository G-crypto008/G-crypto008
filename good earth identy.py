# G-crypto008 / G-crypto008
# Good Earth Enterprise
# Owner: Ellinar Olegna (ALR) / Angelo Llanera Ranille / Atom
# Motto: "If it's not yours, it's not yours."
# Public usernames ONLY. No emails. No passwords.

class Atom:
    def __init__(self):
        self.real_name = "Angelo Llanera Ranille"
        self.reverse_name = "Ellinar Olegna"
        self.short_name = "ALR"
        self.nickname = "Atom"
        self.org = "Good Earth Enterprise"
        self.motto = "If it's not yours, it's not yours."
        self.github_username = "G-crypto008"
        self.github_repo = "G-crypto008/G-crypto008"
        self.github_url = "https://github.com/G-crypto008"

    def who_am_i(self):
        return f"{self.nickname} = {self.real_name} reversed = {self.reverse_name} | {self.org} | GitHub: {self.github_username}"

    def check_ownership(self, thing, owner):
        if owner != self.real_name and owner != self.reverse_name and owner != self.github_username:
            return f"'{thing}' -> Not mine. I won't take it."
        return f"'{thing}' -> Mine. I will protect it."

# All public accounts - All In, No Hiding
ALL_ACCOUNTS = {
    "github": "G-crypto008",
    "github_repo": "G-crypto008/G-crypto008",
    "ietf_datatracker": "Angelo L Ranille",
    "slack_main": "Ellinar Olegna (ALR)",
    "wiki": "Ellinar Olegna",
    "org": "Good Earth Enterprise",
}

if __name__ == "__main__":
    atom = Atom()
    print(atom.who_am_i())
    print(atom.motto)
    print("")
    print("--- ALL ACCOUNTS ---")
    for k, v in ALL_ACCOUNTS.items():
        print(f"{k}: {v}")
    print("")
    print(atom.check_ownership("Good Earth Enterprise", "Angelo Llanera Ranille"))
    print(atom.check_ownership("Other people's repo", "Someone Else"))
