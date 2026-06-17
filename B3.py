from abc import ABC, abstractmethod
class Champion(ABC):
    def __init__(self,champion_id:str,name:str,base_hp:int,base_atk:int):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = base_hp
        self.base_atk = base_atk

    @abstractmethod
    def calculate_skill_damage(self):
        pass
    def get_combat_power(self):
        return self.base_hp + (self.calculate_skill_damage() *1.5)
    def __add__(self, other):
        return self.get_combat_power() + other.get_combat_power()
    def __gt__(self, other):
        return self.get_combat_power() > other.get_combat_power()
    
class Warrior(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk,shield_bonus:int):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.shield_bonus = shield_bonus
    def calculate_skill_damage(self):
        return self.base_atk *2 + self.shield_bonus
class Mage(Champion):
    def __init__(self, champion_id, name, base_hp, base_atk,ability_power:float):
        super().__init__(champion_id, name, base_hp, base_atk)
        self.ability_power = ability_power 
    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power
def display_champion_pool(champion_pool):
    if champion_pool == []:
        print("Danh sách trống")
    else:
        print("--- DANH SÁCH QUÂN CỜ TRONG BỂ TƯỚNG ---")
        print(f"{'Mã':<6} | {'Tên tướng':<20} | {'Hệ':<10} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<20} | {'Chiến lực':<10}")
        print("="*95)
        for item in champion_pool:
            if isinstance(item,Warrior):
                he_toc = "Warrior"
                special = f"Armor: {item.shield_bonus}"
            elif isinstance(item,Mage):
                he_toc = "Mage"
                special = f"Mana: {item.ability_power}"
            print(f"{item.champion_id :<6} | {item.name :<20} | {he_toc :<10} | {item.base_hp :<5} | {item.base_atk :<5} | {special :<20} | {item.get_combat_power() :<10}")
def add_hero(champion_pool):
    print("---TẠO TƯỚNG---")
    print("1. Warrior")
    print("2. Mage")
    option = int(input("Mời chọn: "))
    if option == 1:
        print("Tạo tướng Warrior")
        new_id = input("Nhập mã tướng: ").upper().strip()
        for item in champion_pool:
            if new_id == item.champion_id:
                print("Mã tướng đã tồn tại")
                return
        new_name = input("Nhập tên tướng: ").strip().title()
        input_hp = int(input("Nhập hp(>0): "))
        input_atk = int(input("Nhập ATK(>0): "))
        input_armor = int(input("Nhập giáp: "))

        new_hero = Warrior(
            new_id,
            new_name,
            input_hp,
            input_atk,
            input_armor
            )
        champion_pool.append(new_hero)
        print("Thêm anh hùng thành công")
    elif option == 2:
        print("Tạo tướng Mage")
        new_id = input("Nhập mã tướng: ").strip().upper()
        for item in champion_pool:
            if new_id == item.champion_id:
                print("Mã tướng đã tồn tại")
                return
        new_name = input("Nhập tên tướng: ").strip().title()
        input_hp = int(input("Nhập hp(>0): "))
        input_atk = int(input("Nhập ATK(>0): "))
        input_mana = int(input("Nhập mana: "))

        new_hero = Mage(
            new_id,
            new_name,
            input_hp,
            input_atk,
            input_mana
        )
        champion_pool.append(new_hero)
        print("Thêm anh hùng thành công")
    else:
        print("lựa chọn không hợp lệ")
def compare_hero(champion_pool):
    input_id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
    input_id2 = input("Nhập mã tướng thứ hai: ").strip().upper()
    champ1 = None
    champ2 = None

    for item in champion_pool:
        if item.champion_id == input_id1:
            champ1 = item
        if item.champion_id == input_id2:
            champ2 = item
    if champ1 is None or champ2 is None:
        print("Không tìm thấy mã anh hùng")
        return
    if champ1 > champ2:
        print(f"Tướng {champ1.name} mạnh hớn tướng {champ2.name}")
    elif champ2 > champ1:
        print(f"tướng {champ2.name} mạnh hơn {champ1.name}")
    else:
        print("Hai tướng có chiến lực bằng nhau")
def calculate_team_power(champion_pool):
    print("--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
    ids = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").upper().split(",")
    team = []
    for champion_id in ids:
        champion_id = champion_id.strip()
        for item in champion_pool:
            if item.champion_id == champion_id:
                team.append(item)
                break
    if team == []:
        print("Không có tướng hợp lệ trong đội hình!")
        return
    print("Danh sách đội hình:")
    for i, item in enumerate(team, start=1):
        print(f"{i}. {item.champion_id} - {item.name} | Chiến lực: {item.get_combat_power()}")
    total_power = team[0].get_combat_power()
    for item in team[1:]:
        total_power += item.get_combat_power()
    print(f"Tổng chiến lực đội hình: {total_power}")
def main():
    champion_pool = [
        Warrior("WAR01","Rikkei Knight",1200,300,150),
        Warrior("WAR02","Steel Guardian",1500,250,200),
        Mage("MAG01","Rikkei Wizard",800,500,2.0)
    ]
    choice = 0
    while choice != 5:
        print("1. Hiển thị bể tướng hiện có")
        print("2. Thêm quân cờ mới")
        print("3. So sánh 2 quân cờ")
        print("4. Tính tổng chiến lực Đội Hình Ra Sân")
        print("5. Thoát chương trình ")

        choice = input("Chọn chức năng: ")
        match choice:
            case "1":
                display_champion_pool(champion_pool)
            case "2":
                add_hero(champion_pool)
            case "3":
                compare_hero(champion_pool)
            case "4":
                calculate_team_power(champion_pool)
            case "5":
                print("Thoát chương trình")
                break
            case _:
                print("Lỗi vui lòng nhập lại")
if __name__ == "__main__":
    main()