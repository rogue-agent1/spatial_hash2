#!/usr/bin/env python3
"""spatial_hash2 — Spatial hash grid for collision detection. Zero deps."""
class SpatialHash:
    def __init__(self, cell_size=10):
        self.cell_size = cell_size
        self.grid = {}
    def _key(self, x, y): return (int(x // self.cell_size), int(y // self.cell_size))
    def insert(self, obj_id, x, y):
        key = self._key(x, y)
        self.grid.setdefault(key, set()).add((obj_id, x, y))
    def query(self, x, y, radius):
        results = []
        r = int(radius // self.cell_size) + 1
        cx, cy = self._key(x, y)
        for dx in range(-r, r+1):
            for dy in range(-r, r+1):
                for obj_id, ox, oy in self.grid.get((cx+dx, cy+dy), set()):
                    if (ox-x)**2 + (oy-y)**2 <= radius**2:
                        results.append((obj_id, ox, oy))
        return results
def main():
    import random; random.seed(42)
    sh = SpatialHash(20)
    for i in range(100):
        sh.insert(i, random.uniform(0,200), random.uniform(0,200))
    near = sh.query(100, 100, 30)
    print(f"Spatial Hash: 100 objects, query(100,100,r=30) -> {len(near)} found")
    for oid, x, y in near[:5]: print(f"  obj{oid} ({x:.1f}, {y:.1f})")
if __name__ == "__main__": main()
