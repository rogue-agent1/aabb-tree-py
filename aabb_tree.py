#!/usr/bin/env python3
"""AABB tree for broadphase collision detection."""
import sys

class AABB:
    def __init__(self, min_x, min_y, max_x, max_y):
        self.min_x=min_x; self.min_y=min_y; self.max_x=max_x; self.max_y=max_y
    def area(self): return (self.max_x-self.min_x)*(self.max_y-self.min_y)
    def merge(self, other):
        return AABB(min(self.min_x,other.min_x), min(self.min_y,other.min_y),
                   max(self.max_x,other.max_x), max(self.max_y,other.max_y))
    def overlaps(self, other):
        return not (self.max_x<other.min_x or other.max_x<self.min_x or
                   self.max_y<other.min_y or other.max_y<self.min_y)

class AABBNode:
    def __init__(self, aabb, data=None):
        self.aabb=aabb; self.data=data; self.left=None; self.right=None; self.leaf=data is not None

class AABBTree:
    def __init__(self): self.root = None
    def insert(self, aabb, data):
        new = AABBNode(aabb, data)
        if not self.root: self.root = new; return
        self._insert(self.root, new)
    def _insert(self, node, new):
        if node.leaf:
            parent = AABBNode(node.aabb.merge(new.aabb))
            parent.left = node; parent.right = new
            if self.root == node: self.root = parent
            return parent
        cost_left = node.left.aabb.merge(new.aabb).area()
        cost_right = node.right.aabb.merge(new.aabb).area()
        if cost_left < cost_right: node.left = self._insert(node.left, new)
        else: node.right = self._insert(node.right, new)
        node.aabb = node.left.aabb.merge(node.right.aabb)
        return node
    def query(self, aabb):
        results = []; self._query(self.root, aabb, results); return results
    def _query(self, node, aabb, results):
        if not node or not node.aabb.overlaps(aabb): return
        if node.leaf: results.append(node.data); return
        self._query(node.left, aabb, results); self._query(node.right, aabb, results)

if __name__ == "__main__":
    tree = AABBTree()
    objects = [("player", 10,10,20,20), ("enemy1", 15,15,25,25), ("wall", 50,50,60,60), ("enemy2", 18,12,28,22)]
    for name, *coords in objects: tree.insert(AABB(*coords), name)
    hits = tree.query(AABB(12,12,22,22))
    print(f"Collisions with (12,12)-(22,22): {hits}")
