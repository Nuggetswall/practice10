import pygame

def main():
    pygame.init()
    # Немного увеличим окно для удобства
    screen = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Моя Рисовалка")
    clock = pygame.time.Clock()
    
    # --- НАСТРОЙКА ШРИФТА ---
    pygame.font.init()
    # Используем стандартный системный шрифт Arial, размер 18
    font = pygame.font.SysFont("arial", 18) 
    
    # --- СОЗДАЕМ ХОЛСТ ДЛЯ РИСОВАНИЯ ---
    # Surface - это отдельная поверхность, как виртуальный лист бумаги
    canvas = pygame.Surface((800, 600))
    canvas.fill((255, 255, 255)) # Заливаем холст белым цветом
    
    radius = 15
    color = (0, 0, 255)       
    brush_shape = 'circle'    
    last_pos = None           
    show_help = True          # Переменная-переключатель для показа инструкции
    
    # Список строк нашей инструкции
    instructions = [
        "H - Скрыть/Показать эту подсказку",
        "ЛКМ (удерживать) - Рисовать",
        "Стрелки Вверх/Вниз - Изменить размер кисти",
        "C / Q - Круглая / Квадратная кисть",
        "R / G / B - Красный / Зеленый / Синий цвет",
        "E - Ластик",
        "Пробел - Очистить весь холст"
    ]
    
    while True:
        pressed = pygame.key.get_pressed()
        alt_held = pressed[pygame.K_LALT] or pressed[pygame.K_RALT]
        ctrl_held = pressed[pygame.K_LCTRL] or pressed[pygame.K_RCTRL]
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_w and ctrl_held:
                    return
                if event.key == pygame.K_F4 and alt_held:
                    return
                if event.key == pygame.K_ESCAPE:
                    return
                
                # --- УПРАВЛЕНИЕ ИНСТРУКЦИЕЙ И ХОЛСТОМ ---
                if event.key == pygame.K_h:
                    show_help = not show_help     # Переключаем показ подсказки
                if event.key == pygame.K_SPACE:
                    canvas.fill((255, 255, 255))  # Очищаем холст белым цветом
                
                # --- ВЫБОР ЦВЕТА И ЛАСТИК ---
                if event.key == pygame.K_r:
                    color = (255, 0, 0)       
                elif event.key == pygame.K_g:
                    color = (0, 255, 0)       
                elif event.key == pygame.K_b:
                    color = (0, 0, 255)       
                elif event.key == pygame.K_e:
                    color = (255, 255, 255)   
                
                # --- ВЫБОР ФОРМЫ КИСТИ ---
                elif event.key == pygame.K_c:
                    brush_shape = 'circle'    
                elif event.key == pygame.K_q:
                    brush_shape = 'rect'      
                
                # --- ИЗМЕНЕНИЕ ТОЛЩИНЫ КИСТИ ---
                elif event.key == pygame.K_UP:
                    radius = min(200, radius + 5) 
                elif event.key == pygame.K_DOWN:
                    radius = max(1, radius - 5)   
            
            # --- ЛОГИКА РИСОВАНИЯ (теперь рисуем на canvas) ---
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1: 
                    drawLineBetween(canvas, event.pos, event.pos, radius, color, brush_shape)
                    last_pos = event.pos
            
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    last_pos = None
            
            if event.type == pygame.MOUSEMOTION:
                if pygame.mouse.get_pressed()[0]: 
                    current_pos = event.pos
                    if last_pos is None:
                        last_pos = current_pos
                    
                    drawLineBetween(canvas, last_pos, current_pos, radius, color, brush_shape)
                    last_pos = current_pos

        # --- ОТРИСОВКА НА ЭКРАН ---
        # 1. Сначала копируем наш холст с рисунком на главный экран
        screen.blit(canvas, (0, 0))
        
        # 2. Если включена подсказка, рисуем текст поверх холста
        if show_help:
            y_offset = 10 # Отступ сверху
            for line in instructions:
                # Рендерим текст: (строка, сглаживание, цвет RGB)
                # Цвет текста темно-серый, чтобы легко читался
                text_surface = font.render(line, True, (50, 50, 50)) 
                # Накладываем текст на экран с отступом слева 10 пикселей
                screen.blit(text_surface, (10, y_offset))
                y_offset += 25 # Сдвигаем следующую строку ниже
                
        pygame.display.flip()
        clock.tick(60)

def drawLineBetween(surface, start, end, width, color, brush_shape):
    # Обрати внимание: теперь функция принимает surface (поверхность), 
    # на которой нужно рисовать, а не жестко screen.
    dx = start[0] - end[0]
    dy = start[1] - end[1]
    iterations = max(abs(dx), abs(dy))
    
    if iterations == 0:
        iterations = 1
        
    for i in range(iterations):
        progress = 1.0 * i / iterations
        aprogress = 1 - progress
        
        x = int(aprogress * start[0] + progress * end[0])
        y = int(aprogress * start[1] + progress * end[1])
        
        if brush_shape == 'circle':
            pygame.draw.circle(surface, color, (x, y), width)
        elif brush_shape == 'rect':
            rect = pygame.Rect(x - width, y - width, width * 2, width * 2)
            pygame.draw.rect(surface, color, rect)

main()