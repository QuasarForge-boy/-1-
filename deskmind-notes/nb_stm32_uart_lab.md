# STM32 UART 中断与环形缓冲实验 · 工程复盘

- 笔记本 ID：nb_stm32_uart_lab
- 识图方案：embedded_v2
- 时间戳：2026-12-01T15:33:43.001Z

> 思路溯源批注：暂无

## 工程拓扑

```mermaid
graph LR
  N0["N01 #183; UART RX 引脚 #40;PA3#41;"]
  N1["N02 #183; USART2 中断处理函数"]
  N2["N03 #183; 无锁环形队列"]
  N3["N04 #183; 主循环帧解析器"]
  N0 -->|"RXNE中断"| N1
  N1 -->|"Push"| N2
  N2 -->|"Pop"| N3
```

## Physical Paper Linter 诊断报告

0 ERR / 1 WARN

| 严重等级 | 规则编码 | 节点 | 行号 | 说明 |
| --- | --- | --- | --- | --- |
| WARN | RULE_MISSING_TIMEOUT | N04 | 17 | 节点 N04（主循环帧解析器）涉及串口/协议帧解析，但代码未检测到 timeout 或 watchdog 保护，建议增加状态机超时复位以防止半帧噪声导致通信死锁。 |

## 同步源码 · uart_isr_pipeline.c

```c
#include "stm32f4xx_hal.h"
#define RX_BUF_SIZE 128
volatile uint8_t rx_byte;
uint8_t ring_buffer[RX_BUF_SIZE];
volatile uint16_t head = 0, tail = 0;
void USART2_IRQHandler(void) {
    if (__HAL_UART_GET_FLAG(&huart2, UART_FLAG_RXNE)) {
        rx_byte = (uint8_t)(USART2->DR & 0xFF);
        uint16_t next = (head + 1) % RX_BUF_SIZE;
        if (next != tail) {
            ring_buffer[head] = rx_byte;
            head = next;
        }
        __HAL_UART_CLEAR_PEFLAG(&huart2);
    }
}
void Process_Frame(void) {
    while (tail != head) {
        uint8_t data = ring_buffer[tail];
        tail = (tail + 1) % RX_BUF_SIZE;
        Parse_Protocol_Byte(data);
    }
}
```

## 沉淀知识卡片

- **中断共享变量修饰符 volatile** · ISR 与主循环共享的指针与数据头尾索引变量必须添加 volatile，防止编译器过度优化寄存器缓存而死循环。
- **串口中断中严禁执行耗时操作** · 在 ISR 中禁止调用复杂解码、延时或阻塞函数，否则极易导致下个字符未读取引发 ORE (Overrun Error) 溢出硬件错误。

## 三维尺寸与 BOM 成本

| 节点 | 物料 | 长×宽×高 (mm) | 单价 (元) | 数量 | 小计 (元) |
| --- | --- | --- | ---: | ---: | ---: |
| N01 | UART RX 引脚 (PA3) | 2.5 × 0.5 × 0.2 | 0.05 | 1 | 0.05 |
| N02 | USART2 中断处理函数 | 10 × 10 × 1.4 | 14.50 | 1 | 14.50 |
| N03 | 无锁环形队列 | 0 × 0 × 0 | 0.00 | 1 | 0.00 |
| N04 | 主循环帧解析器 | 0 × 0 × 0 | 0.00 | 1 | 0.00 |
| 合计 |  |  |  |  | 14.55 |
