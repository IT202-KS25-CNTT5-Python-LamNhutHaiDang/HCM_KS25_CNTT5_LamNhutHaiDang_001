from abc import ABC, abstractmethod
class Player():
    def __init__(self, id, name, speed_score, technique_score, goal_score):
        self.id = id
        self.name = name
        self.speed_score = speed_score
        self.technique_score = technique_score
        self.goal_score = goal_score
        self.average_score = 0
        self.performance_type = ""
        
    @staticmethod
    def calculate_average(self):
        self.average_score = self.speed_score * 0.3 + self.technique_score * 0.4 + self.goal_score * 0.3
        
    @staticmethod
    def classify_performance(self):
        if self.average_score < 5:
            self.performance_type = "Dự bị yếu"
        elif 5 <= self.average_score < 6.5:
            self.performance_type = "Trung bình"
        elif 6.5 <= self.average_score < 8.0:
            self.performance_type = "Tốt"
        else:
            self.performance_type = "Ngôi sao"
            
    
class PlayerManager(Player):
    def __init__(self, id, name, speed_score, technique_score, goal_score, average_score, performance_type):
        super().__init__(id, name, speed_score, technique_score, goal_score, average_score, performance_type)
    
    def add_player(self):
        new_id = input("Nhập vào ID cầu thủ: ")
        new_name = input("Nhập vào tên cầu thủ: ")
        new_speed_score = input("Nhập vào điểm tốc độ cầu thủ: ")
        new_technique_score = input("Nhập vào điểm kỹ thuật cầu thủ: ")
        new_goal_score = input("Nhập vào điểm ghi bàn cầu thủ: ")
        
        play = Player(new_id, new_name, new_speed_score,new_technique_score, new_goal_score)
        players.append(play)
        print("Đã thêm thành công cầu thủ!")
    
    def show_all(self):
        title = f"{"ID":<5}|{"Tên":<30}|{"Tốc độ":<10}|{"Kỹ thuật":<10}|{"Ghi bàn":<10}|{"Phong độ trung bình":<20}|{"Phân loại phong độ":<20}|"
        print(f"=" * 5 + "Danh sách cầu thủ" + "=" * 5)
        print("-" * len(title))
        print(title)
        for p in players:
            print(f"{p.id:<5}|{p.name:<30}|{p.speed_score:<10}|{p.technique_score:<10}|{p.goal_score:<10}|{p.average_score:<20}|{p.performance_type:<20}")
        print("-" * len(title))
        pass
    
    def update_player(self):
        pass
    
    def delete_player(self):
        pass
    
    def search_player(self):
        pass

def check_player(players):
    if len(players) == 0:
        return True
    return False

players = []

def main():
    header = f"=" * 5 + "MENU" + "=" * 5
    while True:
        print(header)
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm cầu thủ mới")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xóa cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Thoát")
        print("=" * len(header))
        
        choice = input("Nhập lựa chọn của bạn: ")
        
        match choice:
            case "1":
                PlayerManager.add_player(players)
            case "2":
                if check_player(players):
                    print("Danh sách cầu thủ đang rỗng!")
                    continue
                PlayerManager.show_all(players)
            case "3":
                pass
            case "4":
                pass
            case "5":
                pass
            case "6":
                print("Cảm ơn đã sử dụng chương trình!")
                break
            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập lại")
main()