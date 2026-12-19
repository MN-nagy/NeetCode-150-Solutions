class Solution:

  def isValidSudoku(self, board: list[list[str]]) -> bool:
    n = len(board)

    for idx in range(n):
      row_set = set()
      col_set = set()
      box_set = set()

      for step in range(n):
        r_val = board[idx][step]
        if r_val != ".":
          if r_val in row_set:
            return False
          row_set.add(r_val)

        c_val = board[step][idx]
        if c_val != ".":
          if c_val in col_set:
            return False
          col_set.add(c_val)

        box_r = (idx // 3) * 3 + (step // 3)
        box_c = (idx % 3) * 3 + (step % 3)
        b_val = board[box_r][box_c]
        if b_val != ".":
          if b_val in box_set:
            return False
          box_set.add(b_val)

    return True



class SolutionTwo:
      def isValidSudoku(self, x: list[list[str]]) -> bool:
        rs = [set() for i in range(9)]
        cs = [set() for i in range(9)]
        bs = [set() for i in range(9)]

        for r in range(9):
            for c in range(9):
                v = x[r][c]
                if v == '.':
                    continue

                b = (r // 3) * 3 + c // 3
                if (
                    v in rs[r] or v in cs[c] or v in bs[b]
                ):
                    return False

                rs[r].add(v)
                cs[c].add(v)
                bs[b].add(v)
        return True


