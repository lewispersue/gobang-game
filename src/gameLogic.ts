// 五子棋游戏逻辑

export type Player = 'black' | 'white';
export type CellState = Player | null;
export type BoardState = CellState[][];

export const BOARD_SIZE = 15;

// 初始化空棋盘
export function initializeBoard(): BoardState {
  return Array(BOARD_SIZE).fill(null).map(() => Array(BOARD_SIZE).fill(null));
}

// 检查落子是否有效
export function isValidMove(board: BoardState, row: number, col: number): boolean {
  return row >= 0 && row < BOARD_SIZE && col >= 0 && col < BOARD_SIZE && board[row][col] === null;
}

// 检查是否获胜
export function checkWin(board: BoardState, row: number, col: number, player: Player): boolean {
  const directions = [
    [1, 0],   // 垂直
    [0, 1],   // 水平
    [1, 1],   // 对角线 \
    [1, -1],  // 对角线 /
  ];

  for (const [dx, dy] of directions) {
    let count = 1; // 当前落子

    // 正方向计数
    for (let i = 1; i < 5; i++) {
      const newRow = row + dx * i;
      const newCol = col + dy * i;
      if (newRow < 0 || newRow >= BOARD_SIZE || newCol < 0 || newCol >= BOARD_SIZE) break;
      if (board[newRow][newCol] !== player) break;
      count++;
    }

    // 反方向计数
    for (let i = 1; i < 5; i++) {
      const newRow = row - dx * i;
      const newCol = col - dy * i;
      if (newRow < 0 || newRow >= BOARD_SIZE || newCol < 0 || newCol >= BOARD_SIZE) break;
      if (board[newRow][newCol] !== player) break;
      count++;
    }

    if (count >= 5) return true;
  }

  return false;
}

// 检查是否平局
export function checkDraw(board: BoardState): boolean {
  return board.every(row => row.every(cell => cell !== null));
}

// 获取获胜的五个棋子位置
export function getWinningLine(board: BoardState, row: number, col: number, player: Player): [number, number][] {
  const directions = [
    [1, 0],   // 垂直
    [0, 1],   // 水平
    [1, 1],   // 对角线 \
    [1, -1],  // 对角线 /
  ];

  for (const [dx, dy] of directions) {
    const line: [number, number][] = [[row, col]];

    // 正方向
    for (let i = 1; i < 5; i++) {
      const newRow = row + dx * i;
      const newCol = col + dy * i;
      if (newRow < 0 || newRow >= BOARD_SIZE || newCol < 0 || newCol >= BOARD_SIZE) break;
      if (board[newRow][newCol] !== player) break;
      line.push([newRow, newCol]);
    }

    // 反方向
    for (let i = 1; i < 5; i++) {
      const newRow = row - dx * i;
      const newCol = col - dy * i;
      if (newRow < 0 || newRow >= BOARD_SIZE || newCol < 0 || newCol >= BOARD_SIZE) break;
      if (board[newRow][newCol] !== player) break;
      line.unshift([newRow, newCol]);
    }

    if (line.length >= 5) {
      return line;
    }
  }

  return [[row, col]];
}
