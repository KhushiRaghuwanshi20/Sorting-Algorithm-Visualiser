import pygame
import random
import math

pygame.init()

class DrawInformation:
    BLACK = 0, 0, 0
    WHITE = 255, 255, 255
    GREEN = 0, 255, 0
    RED = 255, 0, 0
    BLUE = 0, 102, 204
    DARK_GRAY = 50, 50, 50
    BACKGROUND_COLOR = WHITE

    GRADIENTS = [
        (128, 128, 128),
        (160, 160, 160),
        (192, 192, 192)
    ]

    FONT = pygame.font.SysFont('comicsans', 15)
    BOLD_FONT = pygame.font.SysFont('comicsans', 16, bold=True)
    LARGE_FONT = pygame.font.SysFont('comicsans', 26, bold=True)

    SIDE_PAD = 100
    TOP_PAD = 175

    def __init__(self, width, height, lst):
        self.width = width
        self.height = height

        self.window = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Sorting Algorithm Visualizer")
        self.set_list(lst)

    def set_list(self, lst):
        self.lst = lst
        self.min_val = min(lst)
        self.max_val = max(lst)

        val_range = self.max_val - self.min_val
        if val_range == 0:
            val_range = 1

        self.block_width = max(1, round((self.width - self.SIDE_PAD) / len(lst)))
        self.block_height = math.floor((self.height - self.TOP_PAD) / val_range)
        self.start_x = self.SIDE_PAD // 2


def draw(draw_info, algo_name, ascending, complexities):
    draw_info.window.fill(draw_info.BACKGROUND_COLOR)

    # Title & Controls Header
    title = draw_info.LARGE_FONT.render(f"{algo_name} - {'Ascending' if ascending else 'Descending'}", 1, draw_info.GREEN)
    draw_info.window.blit(title, (draw_info.width/2 - title.get_width()/2, 5))

    controls = draw_info.FONT.render("R - Reset | SPACE - Start | A - Ascending | D - Descending", 1, draw_info.BLACK)
    draw_info.window.blit(controls, (draw_info.width/2 - controls.get_width()/2, 35))

    sorting_controls1 = draw_info.FONT.render("I - Insertion | S - Selection | B - Bubble | H - Heap | Q - Quick", 1, draw_info.BLACK)
    draw_info.window.blit(sorting_controls1, (draw_info.width/2 - sorting_controls1.get_width()/2, 55))

    sorting_controls2 = draw_info.FONT.render("K - Shell | U - Bucket | M - Merge | X - Radix", 1, draw_info.BLACK)
    draw_info.window.blit(sorting_controls2, (draw_info.width/2 - sorting_controls2.get_width()/2, 75))

    # Complexity Display Box
    box_rect = pygame.Rect(draw_info.width // 2 - 250, 98, 500, 32)
    pygame.draw.rect(draw_info.window, (240, 240, 240), box_rect, border_radius=6)
    pygame.draw.rect(draw_info.window, draw_info.DARK_GRAY, box_rect, width=1, border_radius=6)

    best_str, avg_str, worst_str = complexities
    comp_text = f"Best: {best_str}   |   Average: {avg_str}   |   Worst: {worst_str}"
    rendered_comp = draw_info.BOLD_FONT.render(comp_text, 1, draw_info.BLUE)
    draw_info.window.blit(rendered_comp, (draw_info.width/2 - rendered_comp.get_width()/2, 105))

    draw_list(draw_info)
    pygame.display.update()


def draw_list(draw_info, color_positions={}, clear_bg=False):
    lst = draw_info.lst

    if clear_bg:
        clear_rect = (draw_info.SIDE_PAD // 2, draw_info.TOP_PAD, 
                      draw_info.width - draw_info.SIDE_PAD, draw_info.height - draw_info.TOP_PAD)
        pygame.draw.rect(draw_info.window, draw_info.BACKGROUND_COLOR, clear_rect)

    for i, val in enumerate(lst):
        x = draw_info.start_x + i * draw_info.block_width
        y = draw_info.height - (val - draw_info.min_val) * draw_info.block_height

        color = draw_info.GRADIENTS[i % 3]

        if i in color_positions:
            color = color_positions[i]

        pygame.draw.rect(draw_info.window, color, (x, y, draw_info.block_width, draw_info.height))

    if clear_bg:
        pygame.display.update()


def generate_starting_list(n, min_val, max_val):
    return [random.randint(min_val, max_val) for _ in range(n)]


# ---------------------------------------------------------
# ALGORITHMS
# ---------------------------------------------------------

def insertion_sort(draw_info, ascending=True):
    lst = draw_info.lst
    for i in range(1, len(lst)):
        current = lst[i]
        while True:
            ascending_sort = i > 0 and lst[i - 1] > current and ascending
            descending_sort = i > 0 and lst[i - 1] < current and not ascending

            if not ascending_sort and not descending_sort:
                break

            lst[i] = lst[i - 1]
            i = i - 1
            lst[i] = current
            draw_list(draw_info, {i - 1: draw_info.GREEN, i: draw_info.RED}, True)
            yield True
    return lst


def selection_sort(draw_info, ascending=True):
    lst = draw_info.lst
    for i in range(len(lst)):
        target_idx = i
        for j in range(i + 1, len(lst)):
            if (lst[j] < lst[target_idx] and ascending) or (lst[j] > lst[target_idx] and not ascending):
                target_idx = j
            draw_list(draw_info, {i: draw_info.GREEN, j: draw_info.RED, target_idx: (255, 165, 0)}, True)
            yield True

        lst[i], lst[target_idx] = lst[target_idx], lst[i]
        draw_list(draw_info, {i: draw_info.GREEN, target_idx: draw_info.RED}, True)
        yield True
    return lst


def bubble_sort(draw_info, ascending=True):
    lst = draw_info.lst
    for i in range(len(lst) - 1):
        for j in range(len(lst) - 1 - i):
            num1 = lst[j]
            num2 = lst[j + 1]

            if (num1 > num2 and ascending) or (num1 < num2 and not ascending):
                lst[j], lst[j + 1] = lst[j + 1], lst[j]
                draw_list(draw_info, {j: draw_info.GREEN, j + 1: draw_info.RED}, True)
                yield True
    return lst


def heap_sort(draw_info, ascending=True):
    lst = draw_info.lst
    n = len(lst)

    def heapify(n, i):
        target = i
        left = 2 * i + 1
        right = 2 * i + 2

        if ascending:
            if left < n and lst[left] > lst[target]:
                target = left
            if right < n and lst[right] > lst[target]:
                target = right
        else:
            if left < n and lst[left] < lst[target]:
                target = left
            if right < n and lst[right] < lst[target]:
                target = right

        if target != i:
            lst[i], lst[target] = lst[target], lst[i]
            draw_list(draw_info, {i: draw_info.GREEN, target: draw_info.RED}, True)
            yield True
            yield from heapify(n, target)

    for i in range(n // 2 - 1, -1, -1):
        yield from heapify(n, i)

    for i in range(n - 1, 0, -1):
        lst[i], lst[0] = lst[0], lst[i]
        draw_list(draw_info, {0: draw_info.GREEN, i: draw_info.RED}, True)
        yield True
        yield from heapify(i, 0)

    return lst


def quick_sort(draw_info, ascending=True):
    lst = draw_info.lst

    def quick_sort_helper(start, end):
        if start >= end:
            return

        pivot_val = lst[end]
        i = start - 1

        for j in range(start, end):
            cond = lst[j] < pivot_val if ascending else lst[j] > pivot_val
            if cond:
                i += 1
                lst[i], lst[j] = lst[j], lst[i]
                draw_list(draw_info, {i: draw_info.GREEN, j: draw_info.RED, end: (255, 165, 0)}, True)
                yield True

        lst[i + 1], lst[end] = lst[end], lst[i + 1]
        draw_list(draw_info, {i + 1: draw_info.GREEN, end: draw_info.RED}, True)
        yield True

        pivot_idx = i + 1
        yield from quick_sort_helper(start, pivot_idx - 1)
        yield from quick_sort_helper(pivot_idx + 1, end)

    yield from quick_sort_helper(0, len(lst) - 1)
    return lst


def shell_sort(draw_info, ascending=True):
    lst = draw_info.lst
    n = len(lst)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            temp = lst[i]
            j = i
            while j >= gap and ((lst[j - gap] > temp and ascending) or (lst[j - gap] < temp and not ascending)):
                lst[j] = lst[j - gap]
                j -= gap
                draw_list(draw_info, {j: draw_info.GREEN, i: draw_info.RED}, True)
                yield True
            lst[j] = temp
            draw_list(draw_info, {j: draw_info.GREEN}, True)
            yield True
        gap //= 2

    return lst


def bucket_sort(draw_info, ascending=True):
    lst = draw_info.lst
    if len(lst) == 0:
        return lst

    bucket_count = 10
    max_val, min_val = max(lst), min(lst)
    val_range = (max_val - min_val) / bucket_count

    buckets = [[] for _ in range(bucket_count)]

    for i, num in enumerate(lst):
        idx = int((num - min_val) / val_range)
        if idx >= bucket_count:
            idx = bucket_count - 1
        buckets[idx].append(num)
        draw_list(draw_info, {i: draw_info.RED}, True)
        yield True

    if not ascending:
        buckets.reverse()

    for b in buckets:
        for i in range(1, len(b)):
            key = b[i]
            j = i - 1
            while j >= 0 and b[j] > key:
                b[j + 1] = b[j]
                j -= 1
            b[j + 1] = key

    idx = 0
    for b in buckets:
        for val in b:
            lst[idx] = val
            draw_list(draw_info, {idx: draw_info.GREEN}, True)
            yield True
            idx += 1

    return lst


def merge_sort(draw_info, ascending=True):
    lst = draw_info.lst

    def merge_sort_helper(start, end):
        if end - start <= 1:
            return

        mid = (start + end) // 2
        yield from merge_sort_helper(start, mid)
        yield from merge_sort_helper(mid, end)

        left = lst[start:mid]
        right = lst[mid:end]

        i = j = 0
        k = start

        while i < len(left) and j < len(right):
            cond = left[i] <= right[j] if ascending else left[i] >= right[j]
            if cond:
                lst[k] = left[i]
                i += 1
            else:
                lst[k] = right[j]
                j += 1

            draw_list(draw_info, {k: draw_info.GREEN}, True)
            yield True
            k += 1

        while i < len(left):
            lst[k] = left[i]
            i += 1
            draw_list(draw_info, {k: draw_info.GREEN}, True)
            yield True
            k += 1

        while j < len(right):
            lst[k] = right[j]
            j += 1
            draw_list(draw_info, {k: draw_info.GREEN}, True)
            yield True
            k += 1

    yield from merge_sort_helper(0, len(lst))
    return lst


def radix_sort(draw_info, ascending=True):
    lst = draw_info.lst
    if not lst:
        return lst

    max_val = max(lst)
    exp = 1

    while max_val // exp > 0:
        n = len(lst)
        output = [0] * n
        count = [0] * 10

        for i in range(n):
            index = (lst[i] // exp) % 10
            count[index] += 1
            draw_list(draw_info, {i: draw_info.RED}, True)
            yield True

        for i in range(1, 10):
            count[i] += count[i - 1]

        for i in range(n - 1, -1, -1):
            index = (lst[i] // exp) % 10
            output[count[index] - 1] = lst[i]
            count[index] -= 1

        if not ascending:
            output.reverse()

        for i in range(n):
            lst[i] = output[i]
            draw_list(draw_info, {i: draw_info.GREEN}, True)
            yield True

        exp *= 10

    return lst


# ---------------------------------------------------------
# DRIVER LOOP
# ---------------------------------------------------------

def main():
    run = True
    clock = pygame.time.Clock()

    n = 50
    min_val = 0
    max_val = 100

    lst = generate_starting_list(n, min_val, max_val)
    draw_info = DrawInformation(800, 600, lst)
    sorting = False
    ascending = True

    sorting_algorithm = bubble_sort
    sorting_algo_name = "Bubble Sort"
    complexities = ("O(n)", "O(n²)", "O(n²)")
    sorting_algorithm_generator = None

    while run:
        clock.tick(60)

        if sorting:
            try:
                next(sorting_algorithm_generator)
            except StopIteration:
                sorting = False
        else:
            draw(draw_info, sorting_algo_name, ascending, complexities)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type != pygame.KEYDOWN:
                continue

            if event.key == pygame.K_r:
                lst = generate_starting_list(n, min_val, max_val)
                draw_info.set_list(lst)
                sorting = False
            elif event.key == pygame.K_SPACE and not sorting:
                sorting = True
                sorting_algorithm_generator = sorting_algorithm(draw_info, ascending)
            elif event.key == pygame.K_a and not sorting:
                ascending = True
            elif event.key == pygame.K_d and not sorting:
                ascending = False
            elif event.key == pygame.K_i and not sorting:
                sorting_algorithm = insertion_sort
                sorting_algo_name = "Insertion Sort"
                complexities = ("O(n)", "O(n²)", "O(n²)")
            elif event.key == pygame.K_s and not sorting:
                sorting_algorithm = selection_sort
                sorting_algo_name = "Selection Sort"
                complexities = ("O(n²)", "O(n²)", "O(n²)")
            elif event.key == pygame.K_b and not sorting:
                sorting_algorithm = bubble_sort
                sorting_algo_name = "Bubble Sort"
                complexities = ("O(n)", "O(n²)", "O(n²)")
            elif event.key == pygame.K_h and not sorting:
                sorting_algorithm = heap_sort
                sorting_algo_name = "Heap Sort"
                complexities = ("O(n log n)", "O(n log n)", "O(n log n)")
            elif event.key == pygame.K_q and not sorting:
                sorting_algorithm = quick_sort
                sorting_algo_name = "Quick Sort"
                complexities = ("O(n log n)", "O(n log n)", "O(n²)")
            elif event.key == pygame.K_k and not sorting:
                sorting_algorithm = shell_sort
                sorting_algo_name = "Shell Sort"
                complexities = ("O(n log n)", "O(n log n)", "O(n²)")
            elif event.key == pygame.K_u and not sorting:
                sorting_algorithm = bucket_sort
                sorting_algo_name = "Bucket Sort"
                complexities = ("O(n + k)", "O(n + k)", "O(n²)")
            elif event.key == pygame.K_m and not sorting:
                sorting_algorithm = merge_sort
                sorting_algo_name = "Merge Sort"
                complexities = ("O(n log n)", "O(n log n)", "O(n log n)")
            elif event.key == pygame.K_x and not sorting:
                sorting_algorithm = radix_sort
                sorting_algo_name = "Radix Sort"
                complexities = ("O(nk)", "O(nk)", "O(nk)")

    pygame.quit()


if __name__ == "__main__":
    main()