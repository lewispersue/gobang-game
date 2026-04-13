"""
五子棋游戏单元测试
"""

import unittest
from gobang import GobangGame, Player, GameState, create_game


class TestGobangGame(unittest.TestCase):
    """五子棋游戏测试类"""
    
    def setUp(self):
        """测试前准备"""
        self.game = create_game()
    
    def test_initial_state(self):
        """测试初始状态"""
        self.assertEqual(self.game.current_player, Player.BLACK)
        self.assertEqual(self.game.game_state, GameState.PLAYING)
        self.assertEqual(len(self.game.move_history), 0)
        
        # 棋盘应全为空
        for row in self.game.board:
            for cell in row:
                self.assertEqual(cell, Player.EMPTY.value)
    
    def test_board_size(self):
        """测试棋盘大小"""
        self.assertEqual(len(self.game.board), 15)
        self.assertEqual(len(self.game.board[0]), 15)
    
    def test_valid_move(self):
        """测试有效落子"""
        success, msg = self.game.make_move(7, 7)
        self.assertTrue(success)
        self.assertEqual(self.game.board[7][7], Player.BLACK.value)
        self.assertEqual(self.game.current_player, Player.WHITE)
    
    def test_invalid_move_out_of_bounds(self):
        """测试越界落子"""
        # 测试上边界
        success, msg = self.game.make_move(-1, 7)
        self.assertFalse(success)
        
        # 测试下边界
        success, msg = self.game.make_move(15, 7)
        self.assertFalse(success)
        
        # 测试左边界
        success, msg = self.game.make_move(7, -1)
        self.assertFalse(success)
        
        # 测试右边界
        success, msg = self.game.make_move(7, 15)
        self.assertFalse(success)
    
    def test_invalid_move_occupied(self):
        """测试已有棋子位置落子"""
        self.game.make_move(7, 7)
        success, msg = self.game.make_move(7, 7)
        self.assertFalse(success)
        self.assertIn("已有棋子", msg)
    
    def test_player_switch(self):
        """测试玩家切换"""
        self.game.make_move(7, 7)
        self.assertEqual(self.game.current_player, Player.WHITE)
        
        self.game.make_move(7, 8)
        self.assertEqual(self.game.current_player, Player.BLACK)
        
        self.game.make_move(8, 7)
        self.assertEqual(self.game.current_player, Player.WHITE)
    
    def test_win_horizontal(self):
        """测试水平方向获胜 - 黑子"""
        # 黑子：(7,0), (7,1), (7,2), (7,3), (7,4)
        # 白子下在远处不干扰的位置
        self.game.make_move(7, 0)  # 黑
        self.game.make_move(0, 0)  # 白
        self.game.make_move(7, 1)  # 黑
        self.game.make_move(0, 1)  # 白
        self.game.make_move(7, 2)  # 黑
        self.game.make_move(0, 2)  # 白
        self.game.make_move(7, 3)  # 黑
        self.game.make_move(0, 3)  # 白
        self.game.make_move(7, 4)  # 黑 - 获胜
        
        self.assertEqual(self.game.game_state, GameState.BLACK_WIN)
        self.assertIsNotNone(self.game.winning_line)
        self.assertEqual(len(self.game.winning_line), 5)
    
    def test_win_vertical(self):
        """测试垂直方向获胜 - 黑子"""
        # 黑子垂直五连：(0,7), (1,7), (2,7), (3,7), (4,7)
        self.game.make_move(0, 7)  # 黑
        self.game.make_move(14, 14)  # 白
        self.game.make_move(1, 7)  # 黑
        self.game.make_move(14, 13)  # 白
        self.game.make_move(2, 7)  # 黑
        self.game.make_move(14, 12)  # 白
        self.game.make_move(3, 7)  # 黑
        self.game.make_move(14, 11)  # 白
        self.game.make_move(4, 7)  # 黑 - 获胜
        
        self.assertEqual(self.game.game_state, GameState.BLACK_WIN)
    
    def test_win_diagonal_main(self):
        """测试主对角线获胜 (\) - 黑子"""
        # 黑子主对角线：(0,0), (1,1), (2,2), (3,3), (4,4)
        self.game.make_move(0, 0)  # 黑
        self.game.make_move(14, 14)  # 白
        self.game.make_move(1, 1)  # 黑
        self.game.make_move(14, 13)  # 白
        self.game.make_move(2, 2)  # 黑
        self.game.make_move(14, 12)  # 白
        self.game.make_move(3, 3)  # 黑
        self.game.make_move(14, 11)  # 白
        self.game.make_move(4, 4)  # 黑 - 获胜
        
        self.assertEqual(self.game.game_state, GameState.BLACK_WIN)
    
    def test_win_diagonal_anti(self):
        """测试副对角线获胜 (/) - 黑子"""
        # 黑子副对角线：(4,0), (3,1), (2,2), (1,3), (0,4)
        self.game.make_move(4, 0)  # 黑
        self.game.make_move(14, 14)  # 白
        self.game.make_move(3, 1)  # 黑
        self.game.make_move(14, 13)  # 白
        self.game.make_move(2, 2)  # 黑
        self.game.make_move(14, 12)  # 白
        self.game.make_move(1, 3)  # 黑
        self.game.make_move(14, 11)  # 白
        self.game.make_move(0, 4)  # 黑 - 获胜
        
        self.assertEqual(self.game.game_state, GameState.BLACK_WIN)
    
    def test_win_white(self):
        """测试白子获胜"""
        # 白子水平五连 (7,0)-(7,4)
        # 黑子下在分散的位置，不形成连珠
        self.game.make_move(0, 0)  # 黑
        self.game.make_move(7, 0)  # 白
        self.game.make_move(2, 2)  # 黑
        self.game.make_move(7, 1)  # 白
        self.game.make_move(4, 4)  # 黑
        self.game.make_move(7, 2)  # 白
        self.game.make_move(6, 6)  # 黑
        self.game.make_move(7, 3)  # 白
        self.game.make_move(8, 8)  # 黑
        self.game.make_move(7, 4)  # 白 - 获胜
        
        self.assertEqual(self.game.game_state, GameState.WHITE_WIN)
    
    def test_game_over_no_more_moves(self):
        """测试游戏结束后不能继续落子"""
        # 制造获胜局面 - 黑子水平五连
        self.game.make_move(7, 0)  # 黑
        self.game.make_move(0, 0)  # 白
        self.game.make_move(7, 1)  # 黑
        self.game.make_move(0, 1)  # 白
        self.game.make_move(7, 2)  # 黑
        self.game.make_move(0, 2)  # 白
        self.game.make_move(7, 3)  # 黑
        self.game.make_move(0, 3)  # 白
        self.game.make_move(7, 4)  # 黑 - 获胜
        
        self.assertEqual(self.game.game_state, GameState.BLACK_WIN)
        
        # 尝试继续落子（空位置，但游戏已结束）
        success, msg = self.game.make_move(10, 10)
        self.assertFalse(success)
        self.assertIn("游戏已结束", msg)
    
    def test_reset_game(self):
        """测试重置游戏"""
        # 先下几子
        self.game.make_move(7, 7)
        self.game.make_move(7, 8)
        
        # 重置
        self.game.reset()
        
        self.assertEqual(self.game.current_player, Player.BLACK)
        self.assertEqual(self.game.game_state, GameState.PLAYING)
        self.assertEqual(len(self.game.move_history), 0)
        
        # 棋盘应全为空
        for row in self.game.board:
            for cell in row:
                self.assertEqual(cell, Player.EMPTY.value)
    
    def test_get_game_state(self):
        """测试获取游戏状态"""
        self.game.make_move(7, 7)
        
        state = self.game.get_game_state()
        self.assertIn("board", state)
        self.assertIn("current_player", state)
        self.assertIn("game_state", state)
        self.assertIn("move_count", state)
        self.assertEqual(state["move_count"], 1)
        self.assertEqual(state["current_player"], "WHITE")
    
    def test_move_history(self):
        """测试落子历史记录"""
        self.game.make_move(7, 7)
        self.game.make_move(7, 8)
        self.game.make_move(8, 7)
        
        history = self.game.get_move_history()
        self.assertEqual(len(history), 3)
        self.assertEqual(history[0], (7, 7))
        self.assertEqual(history[1], (7, 8))
        self.assertEqual(history[2], (8, 7))


if __name__ == "__main__":
    unittest.main(verbosity=2)
