import math

def calculate_disk_blocks(size_bytes, block_size=4096):
    """Tính số khối phân vùng (block) tiêu tốn và làm tròn lên"""
    return math.ceil(size_bytes / block_size)