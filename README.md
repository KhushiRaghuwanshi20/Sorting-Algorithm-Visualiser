# 📊 Sorting Algorithm Visualizer

An interactive, web-deployable Python application built with **Pygame** to visualize 9 popular sorting algorithms in real-time. Features live time complexity tracking (Best, Average, Worst) and animated step-by-step sorting logic.

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green?style=for-the-badge&logo=pygame&logoColor=white)
![Pygbag](https://img.shields.io/badge/WebAssembly-Pygbag-orange?style=for-the-badge&logo=webassembly&logoColor=white)

---

## ✨ Features

- **9 Sorting Algorithms**: Visualize Comparison-based and Non-comparison-based algorithms.
- **Dynamic Complexity Dashboard**: Automatically renders Best, Average, and Worst-case time complexities ($\mathcal{O}$) for each selected algorithm inside a dynamic UI panel.
- **Bi-directional Sorting**: Toggle instantly between **Ascending** and **Descending** order.
- **Interactive Controls**: Real-time keyboard listeners to reset, pause, or switch algorithms on the fly.
- **Web-Ready**: Configured with asynchronous `asyncio` loops for seamless deployment to the browser via **Pygbag** and **GitHub Pages**.

---

## 🗂 Supported Algorithms & Complexities

| Key | Algorithm | Best | Average | Worst |
| :---: | :--- | :---: | :---: | :---: |
| **`I`** | Insertion Sort | $\mathcal{O}(n)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ |
| **`S`** | Selection Sort | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ |
| **`B`** | Bubble Sort | $\mathcal{O}(n)$ | $\mathcal{O}(n^2)$ | $\mathcal{O}(n^2)$ |
| **`H`** | Heap Sort | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ |
| **`Q`** | Quick Sort | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n^2)$ |
| **`K`** | Shell Sort | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n^2)$ |
| **`U`** | Bucket Sort | $\mathcal{O}(n + k)$ | $\mathcal{O}(n + k)$ | $\mathcal{O}(n^2)$ |
| **`M`** | Merge Sort | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ | $\mathcal{O}(n \log n)$ |
| **`X`** | Radix Sort | $\mathcal{O}(nk)$ | $\mathcal{O}(nk)$ | $\mathcal{O}(nk)$ |

---

## 🕹 Controls

| Command | Action |
| :--- | :--- |
| **`SPACE`** | Start Sorting Animation |
| **`R`** | Generate New Random Array |
| **`A`** | Set Direction to **Ascending** |
| **`D`** | Set Direction to **Descending** |

---

## 🚀 Running Locally

### Prerequisites
Make sure you have Python installed on your system along with Pygame:
```bash
pip install pygame
