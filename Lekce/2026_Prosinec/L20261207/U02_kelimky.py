levy_kelimek = input("Zadejte obsah levého kelímku: ").strip()
pravy_kelimek = input("Zadejte obsah pravého kelímku: ").strip()

print(f"\nPřed výměnou: {levy_kelimek}, {pravy_kelimek}")

levy_kelimek, pravy_kelimek = pravy_kelimek, levy_kelimek

print(f"Po výměně: {levy_kelimek}, {pravy_kelimek}")
print(f"V levém kelímku je nyní {levy_kelimek} a v pravém {pravy_kelimek}.")
