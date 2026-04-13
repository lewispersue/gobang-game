"""
五子棋游戏后端逻辑模块
Gobang (Five in a Row) Game Backend Logic

棋盘规格：15x15
棋子状态：0=空，1=黑子，2=白子
"""

from enum import Enum
from typing import List, Tuple, Optional


class Player(Enum):
    """玩家枚举"""
    EMPTY = 0
    BLACK = 1  # 黑子先行
    WHITE = 2


class GameState(Enum):
    """游戏状态枚举"""
    PLAYING = "playing"
    BLACK_WIN = "black_win"
    WHITE_WIN = "white_win"
    DRAW = "draw"


class GobangGame:
    """五子棋游戏核心类"""
    
    BOARD_SIZE = 15
    WIN_COUNT = 5  # 五子连珠获胜
    
    def __init__(self):
        """初始化游戏"""
        self.reset()
    
    def reset(self):
        """重置游戏状态"""
        # 15x15 棋盘，0 表示空位
        self.board: List[List[int]] = [
            [Player.EMPTY.value for _ in range(self.BOARD_SIZE)] 
            for _ in range(self.BOARD_SIZE)
        ]
        self.current_player = Player.BLACK  # 黑子先行
        self.game_state = GameState.PLAYING
        self.move_history: List[Tuple[int, int]] = []
        self.winning_line: Optional[List[Tuple[int, int]]] = None
    
    def is_valid_move(self, row: int, col: int) -> bool:
        """
        验证落子是否有效
        
        Args:
            row: 行坐标 (0-14)
            col: 列坐标 (0-14)
        
        Returns:
            bool: 落子是否有效
        """
        # 检查坐标是否在棋盘范围内
        if not (0 <= row < self.BOARD_SIZE and 0 <= col < self.BOARD_SIZE):
            return False
        
        # 检查该位置是否为空
        if self.board[row][col] != Player.EMPTY.value:
            return False
        
        # 检查游戏是否已结束
        if self.game_state != GameState.PLAYING:
            return False
        
        return True
    
    def make_move(self, row: int, col: int) -> Tuple[bool, str]:
        """
        执行落子
        
        Args:
            row: 行坐标
            col: 列坐标
        
        Returns:
            Tuple[bool, str]: (是否成功，消息)
        """
        # 验证落子
        if not self.is_valid_move(row, col):
            if not (0 <= row < self.BOARD_SIZE and 0 <= col < self.BOARD_SIZE):
                return False, "坐标超出棋盘范围"
            if self.board[row][col] != Player.EMPTY.value:
                return False, "该位置已有棋子"
            if self.game_state != GameState.PLAYING:
                return False, f"游戏已结束：{self.game_state.value}"
            return False, "无效落子"
        
        # 落子
        self.board[row][col] = self.current_player.value
        self.move_history.append((row, col))
        
        # 检查胜负
        win_line = self._check_win(row, col)
        if win_line:
            self.game_state = GameState.BLACK_WIN if self.current_player == Player.BLACK else GameState.WHITE_WIN
            self.winning_line = win_line
            return True, f"{'黑' if self.current_player == Player.BLACK else '白'}方获胜！"
        
        # 检查平局（棋盘已满）
        if len(self.move_history) >= self.BOARD_SIZE * self.BOARD_SIZE:
            self.game_state = GameState.DRAW
            return True, "平局！"
        
        # 切换玩家
        self.current_player = Player.WHITE if self.current_player == Player.BLACK else Player.BLACK
        return True, "落子成功"
    
    def _check_win(self, row: int, col: int) -> Optional[List[Tuple[int, int]]]:
        """
        检查是否有五子连珠
        
        Args:
            row: 最后落子的行坐标
            col: 最后落子的列坐标
        
        Returns:
            Optional[List[Tuple[int, int]]]: 获胜的棋子坐标列表，如无获胜则返回 None
        """
        player = self.board[row][col]
        
        # 四个方向：水平、垂直、主对角线、副对角线
        directions = [
            (0, 1),   # 水平
            (1, 0),   # 垂直
            (1, 1),   # 主对角线 (\)
            (1, -1),  # 副对角线 (/)
        ]
        
        for dr, dc in directions:
            line = self._check_direction(row, col, dr, dc, player)
            if line:
                return line
        
        return None
    
    def _check_direction(self, row: int, col: int, dr: int, dc: int, player: int) -> Optional[List[Tuple[int, int]]]:
        """
        检查指定方向是否有五子连珠
        
        Args:
            row: 起始行坐标
            col: 起始列坐标
            dr: 行方向增量
            dc: 列方向增量
            player: 玩家标识
        
        Returns:
            Optional[List[Tuple[int, int]]]: 连珠的坐标列表
        """
        # 向两个方向延伸查找
        line = [(row, col)]
        
        # 正方向
        r, c = row + dr, col + dc
        while 0 <= r < self.BOARD_SIZE and 0 <= c < self.BOARD_SIZE and self.board[r][c] == player:
            line.append((r, c))
            r += dr
            c += dc
        
        # 反方向
        r, c = row - dr, col - dc
        while 0 <= r < self.BOARD_SIZE and 0 <= c < self.BOARD_SIZE and self.board[r][c] == player:
            line.append((r, c))
            r -= dr
            c -= dc
        
        if len(line) >= self.WIN_COUNT:
            return line[:self.WIN_COUNT]  # 返回连续的五子
        
        return None
    
    def get_board(self) -> List[List[int]]:
        """获取棋盘状态副本"""
        return [row[:] for row in self.board]
    
    def get_game_state(self) -> dict:
        """
        获取完整游戏状态
        
        Returns:
            dict: 游戏状态信息
        """
        return {
            "board": self.get_board(),
            "current_player": self.current_player.name,
            "game_state": self.game_state.value,
            "move_count": len(self.move_history),
            "winning_line": self.winning_line,
        }
    
    def get_move_history(self) -> List[Tuple[int, int]]:
        """获取落子历史"""
        return self.move_history.copy()


# 辅助函数
def create_game() -> GobangGame:
    """创建新游戏实例"""
    return GobangGame()


if __name__ == "__main__":
    # 简单测试
    game = create_game()
    print("五子棋游戏初始化完成！")
    print(f"棋盘大小：{game.BOARD_SIZE}x{game.BOARD_SIZE}")
    print(f"当前玩家：{game.current_player.name}")
    
    # 测试落子
    success, msg = game.make_move(7, 7)
    print(f"落子 (7,7): {msg}")
    
    success, msg = game.make_move(7, 8)
    print(f"落子 (7,8): {msg}")
    
    print(f"\n游戏状态：{game.get_game_state()['game_state']}")
