import random

# ----------------------------
# Base Character class
# ----------------------------
class Character:
    def __init__(self, name, health, attack_power, dmg_range=(0.85, 1.15)):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.dmg_range = dmg_range  # random damage multiplier range
        self.block_next = False     # can be used by abilities (e.g., shield)
        self.evade_next = False     # can be used by abilities (e.g., evade)

    def attack(self, opponent):
        """Deal randomized damage within a range."""
        dmg = self._roll_damage()
        opponent.take_damage(dmg, attacker_name=self.name)

    def _roll_damage(self):
        low, high = self.dmg_range
        multiplier = random.uniform(low, high)
        return max(1, int(self.attack_power * multiplier))

    def take_damage(self, damage, attacker_name="Unknown"):
        """Handle blocking/evading and apply damage."""
        if self.evade_next:
            self.evade_next = False
            print(f"{self.name} EVADES the attack from {attacker_name}!")
            return

        if self.block_next:
            self.block_next = False
            reduced = max(0, damage - 9999)  # effectively blocks all damage
            # keep it explicit for learning:
            print(f"{self.name} BLOCKS the attack from {attacker_name}!")
            damage = reduced

        self.health -= damage
        print(f"{attacker_name} hits {self.name} for {damage} damage!")

        if self.health <= 0:
            self.health = 0
            print(f"{self.name} has been defeated!")

    def heal(self):
        """Restore health but do not exceed maximum."""
        # random healing keeps the game dynamic
        amount = random.randint(18, 30)
        old = self.health
        self.health = min(self.max_health, self.health + amount)
        print(f"{self.name} heals for {self.health - old} HP! ({self.health}/{self.max_health})")

    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")


# ----------------------------
# Hero classes
# ----------------------------
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25, dmg_range=(0.9, 1.2))

    # Ability 1
    def power_strike(self, opponent):
        """Big single hit."""
        dmg = int(self._roll_damage() * 1.4)
        print(f"{self.name} uses POWER STRIKE!")
        opponent.take_damage(dmg, attacker_name=self.name)

    # Ability 2
    def battle_cry(self):
        """Boost next attack power temporarily."""
        boost = random.randint(5, 10)
        self.attack_power += boost
        print(f"{self.name} uses BATTLE CRY! Attack Power +{boost} for the rest of the fight!")


class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35, dmg_range=(0.85, 1.25))

    # Ability 1
    def fireball(self, opponent):
        dmg = int(self._roll_damage() * 1.3)
        print(f"{self.name} casts FIREBALL!")
        opponent.take_damage(dmg, attacker_name=self.name)

    # Ability 2
    def arcane_shield(self):
        """Block the next incoming attack."""
        self.block_next = True
        print(f"{self.name} casts ARCANE SHIELD! (Blocks next attack)")


# New class 1: Archer
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=115, attack_power=28, dmg_range=(0.85, 1.2))

    # Ability 1
    def quick_shot(self, opponent):
        """Two lighter hits."""
        print(f"{self.name} uses QUICK SHOT! (Two arrows)")
        for i in range(2):
            dmg = max(1, int(self._roll_damage() * 0.75))
            opponent.take_damage(dmg, attacker_name=self.name)

    # Ability 2
    def evade(self):
        """Evade the next attack."""
        self.evade_next = True
        print(f"{self.name} uses EVADE! (Evades next attack)")


# New class 2: Paladin
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=155, attack_power=20, dmg_range=(0.9, 1.15))

    # Ability 1
    def holy_strike(self, opponent):
        """Bonus damage hit + a small self-heal."""
        dmg = int(self._roll_damage() * 1.25)
        print(f"{self.name} uses HOLY STRIKE!")
        opponent.take_damage(dmg, attacker_name=self.name)
        # small sustain
        old = self.health
        self.health = min(self.max_health, self.health + 8)
        gained = self.health - old
        if gained > 0:
            print(f"{self.name} is restored by holy light for {gained} HP! ({self.health}/{self.max_health})")

    # Ability 2
    def divine_shield(self):
        """Blocks the next attack."""
        self.block_next = True
        print(f"{self.name} uses DIVINE SHIELD! (Blocks next attack)")


# ----------------------------
# Evil Wizard
# ----------------------------
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15, dmg_range=(0.8, 1.2))

    def regenerate(self):
        regen = random.randint(4, 8)
        old = self.health
        self.health = min(self.max_health, self.health + regen)
        print(f"{self.name} regenerates {self.health - old} health! Current health: {self.health}/{self.max_health}")

    def dark_bolt(self, opponent):
        """Wizard sometimes uses a stronger attack."""
        dmg = int(self._roll_damage() * 1.35)
        print(f"{self.name} casts DARK BOLT!")
        opponent.take_damage(dmg, attacker_name=self.name)

    def take_turn(self, opponent):
        """Wizard AI: regenerate then attack (sometimes special)."""
        self.regenerate()
        if random.random() < 0.25:
            self.dark_bolt(opponent)
        else:
            self.attack(opponent)


# ----------------------------
# Game flow helpers
# ----------------------------
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Paladin")

    class_choice = input("Enter the number of your class choice: ").strip()
    name = input("Enter your character's name: ").strip() or "Hero"

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        return Archer(name)
    elif class_choice == '4':
        return Paladin(name)
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)


def use_special_ability(player, wizard):
    """Show the correct ability menu based on class and execute."""
    print("\nChoose a special ability:")

    if isinstance(player, Warrior):
        print("1. Power Strike (big hit)")
        print("2. Battle Cry (increase attack power)")
        pick = input("Ability: ").strip()
        if pick == '1':
            player.power_strike(wizard)
        elif pick == '2':
            player.battle_cry()
        else:
            print("Invalid ability choice.")

    elif isinstance(player, Mage):
        print("1. Fireball (bonus damage)")
        print("2. Arcane Shield (block next attack)")
        pick = input("Ability: ").strip()
        if pick == '1':
            player.fireball(wizard)
        elif pick == '2':
            player.arcane_shield()
        else:
            print("Invalid ability choice.")

    elif isinstance(player, Archer):
        print("1. Quick Shot (two arrows)")
        print("2. Evade (evade next attack)")
        pick = input("Ability: ").strip()
        if pick == '1':
            player.quick_shot(wizard)
        elif pick == '2':
            player.evade()
        else:
            print("Invalid ability choice.")

    elif isinstance(player, Paladin):
        print("1. Holy Strike (bonus damage + small heal)")
        print("2. Divine Shield (block next attack)")
        pick = input("Ability: ").strip()
        if pick == '1':
            player.holy_strike(wizard)
        elif pick == '2':
            player.divine_shield()
        else:
            print("Invalid ability choice.")


def battle(player, wizard):
    print("\n==============================")
    print(f"{player.name} vs {wizard.name}")
    print("==============================")

    turn_count = 1

    while wizard.health > 0 and player.health > 0:
        print(f"\n--- Turn {turn_count}: Your Turn ---")
        print("1. Attack")
        print("2. Use Special Ability")
        print("3. Heal")
        print("4. View Stats")

        choice = input("Choose an action: ").strip()

        if choice == '1':
            player.attack(wizard)
        elif choice == '2':
            use_special_ability(player, wizard)
        elif choice == '3':
            player.heal()
        elif choice == '4':
            player.display_stats()
            wizard.display_stats()
            # let them choose again without losing a turn
            continue
        else:
            print("Invalid choice. Try again.")
            continue

        # Check wizard defeat
        if wizard.health <= 0:
            break

        print(f"\n--- Turn {turn_count}: Wizard's Turn ---")
        wizard.take_turn(player)

        if player.health <= 0:
            break

        turn_count += 1

    # End messages
    print("\n==============================")
    if wizard.health <= 0 and player.health > 0:
        print(f"🏆 VICTORY! {player.name} has defeated {wizard.name}!")
    elif player.health <= 0:
        print(f"💀 DEFEAT! {player.name} has fallen... {wizard.name} reigns!")
    print("==============================")


def main():
    player = create_character()
    wizard = EvilWizard("The Dark Wizard")
    battle(player, wizard)


if __name__ == "__main__":
    main()
