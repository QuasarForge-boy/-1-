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