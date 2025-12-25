user_profile = {
    "name": "Mark Constable",
    "balance": 12,
    "is_rich": True
}

def buy_coffee(user_profile):
    user_profile["balance"] -= 5
    print(f"Coffee bought! New Balance is {user_profile['balance']}.")

buy_coffee(user_profile)