import React, { useState, useCallback } from 'react';
import {
  initializeBoard,
  isValidMove,
  checkWin,
  checkDraw,
  getWinningLine,
  type Player,
  type BoardState,
} from '../gameLogic';
import Board from './Board';
import './Game.css';

const Game: React.FC = () => {
  const [board, setBoard] = useState<BoardState>(initializeBoard);
  const [currentPlayer, setCurrentPlayer] = useState<Player>('black');
  const [winner, setWinner] = useState<Player | 'draw' | null>(null);
  const [winningLine, setWinningLine] = useState<[number, number][] | undefined>(undefined);
  const [moveCount, setMoveCount] = useState(0);

  const handleMove = useCallback((row: number, col: number) => {
    if (winner || !isValidMove(board, row, col)) {
      return;
    }

    const newBoard = board.map(r => [...r]);
    newBoard[row][col] = currentPlayer;
    setBoard(newBoard);
    setMoveCount(prev => prev + 1);

    // 检查是否获胜
    if (checkWin(newBoard, row, col, currentPlayer)) {
      setWinner(currentPlayer);
      setWinningLine(getWinningLine(newBoard, row, col, currentPlayer));
      return;
    }

    // 检查是否平局
    if (checkDraw(newBoard)) {
      setWinner('draw');
      return;
    }

    // 切换玩家
    setCurrentPlayer(currentPlayer === 'black' ? 'white' : 'black');
  }, [board, currentPlayer, winner]);

  const resetGame = useCallback(() => {
    setBoard(initializeBoard());
    setCurrentPlayer('black');
    setWinner(null);
    setWinningLine(undefined);
    setMoveCount(0);
  }, []);

  const getStatusMessage = () => {
    if (winner === 'draw') {
      return '🤝 平局！';
    }
    if (winner) {
      return `🎉 ${winner === 'black' ? '黑方' : '白方'} 获胜！`;
    }
    return `当前：${currentPlayer === 'black' ? '黑方' : '白方'} 落子`;
  };

  return (
    <div className="game">
      <h1 className="game-title">🎮 五子棋</h1>
      
      <div className="game-info">
        <div className={`status ${winner ? 'game-over' : ''}`}>
          {getStatusMessage()}
        </div>
        <div className="move-count">
          步数：{moveCount}
        </div>
      </div>

      <Board
        board={board}
        onMove={handleMove}
        disabled={winner !== null}
        winningLine={winningLine}
      />

      <div className="game-controls">
        <button className="reset-button" onClick={resetGame}>
          🔄 重新开始
        </button>
      </div>

      {winner && (
        <div className="game-over-overlay">
          <div className="game-over-modal">
            <h2>{getStatusMessage()}</h2>
            <button className="play-again-button" onClick={resetGame}>
              🎯 再来一局
            </button>
          </div>
        </div>
      )}
    </div>
  );
};

export default Game;
