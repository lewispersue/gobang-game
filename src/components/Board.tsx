import type { BoardState } from '../gameLogic';
import './Board.css';

interface BoardProps {
  board: BoardState;
  onMove: (row: number, col: number) => void;
  disabled: boolean;
  winningLine?: [number, number][];
}

const Board: React.FC<BoardProps> = ({
  board,
  onMove,
  disabled,
  winningLine,
}) => {
  // 检查某个位置是否在获胜线上
  const isWinningCell = (row: number, col: number): boolean => {
    if (!winningLine) return false;
    return winningLine.some(([r, c]) => r === row && c === col);
  };

  const handleClick = (row: number, col: number) => {
    if (!disabled && board[row][col] === null) {
      onMove(row, col);
    }
  };

  return (
    <div className="board-container">
      <div className="board">
        {board.map((row, rowIndex) => (
          <div key={rowIndex} className="board-row">
            {row.map((cell, colIndex) => (
              <div
                key={colIndex}
                className={`cell ${isWinningCell(rowIndex, colIndex) ? 'winning-cell' : ''}`}
                onClick={() => handleClick(rowIndex, colIndex)}
              >
                {cell && (
                  <div className={`piece ${cell}`}>
                    {isWinningCell(rowIndex, colIndex) && (
                      <div className="winning-marker">✓</div>
                    )}
                  </div>
                )}
              </div>
            ))}
          </div>
        ))}
      </div>
    </div>
  );
};

export default Board;
