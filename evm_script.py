from dataclasses import dataclass
from typing import List

@dataclass
class Task:
    name: str # название проекта(задачи)
    planned_cost: float # планируемая стоимость проекта(бюджет)
    percent_complete: float # фактический процент выполнения проекта

class ProjectEVMTracker:
    """ Класс для расчета метрик EVM. Позволяет понять реальное состояние проекта по базовому треугольнику IT-проекта. """
    def __init__(self, total_budget: float, planned_duration_days:int):
        self.total_budget = total_budget
        self.planned_duration= planned_duration_days
        self.tasks: List[Task] = []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def calculate_metrics(self, current_day: int, actual_cost_spent:float):
        # 1. Рассчитываем PV(Planned Value): плановая стоимость проекта - сколько должны были сделать к текущему дню, исходя из предложения, что бюджет выгорает равномерно по дням
        pv = self.total_budget * (current_day / self.planned_duration)
        
        # 2. EV(Earned Value) - освоенный объем проекта - сколько реально сделано/выполнено (в денежном измерении)
        ev = sum(task.planned_cost * task.percent_complete for task in self.tasks)
        
        # 3. AC(Actual Cost) - фактическая стоимость - сколько реально затрачено денежных средств
        ac = actual_cost_spent
        
        # расчет отклонений (variance)
        cv = ev - ac # Cost Variance (отклонение по стоимости), если >0, то хорошо
        sv = ev - pv # Schedule Variance (отклонение по графику), если >0, то хорошо
        
        # расчет индексов эффекртивности (parfomance indexes)
        cpi = ev / ac if ac > 0 else 0 # Cost Perfomance, если >1, то хорошо
        spi = ev / pv if pv > 0 else 0 # Schedule Perfomance, если >1, то хорошо
        
        # прогноз (Forecast)
        eac = self.total_budget / cpi if cpi > 0 else 0 # Estimate at Completion (прогноз итогового бюджета)
        
        self._print_report(current_day, pv, ev, ac, cv, sv, cpi, spi, eac)

    def _print_report(self, day, pv, ev, ac, cv, sv, cpi, spi, eac):
        # Определение текстовых статусов для наглядности отчета
        cost_status = "Перерасход бюджета" if cv < 0 else "В рамках бюджета"
        schedule_status = "Отставание от графика" if sv < 0 else "Опережение графика"
        
        # Динамические рамки из символов '+'
        border = "+" * 40
        
        print(f"\n{border}")
        print(f"ОТЧЕТ EVM. ДЕНЬ {day}")
        print(f"{border}")
        print(f"Плановый объем (PV): {pv:,.2f} руб.")
        print(f"Освоенный объем (EV): {ev:,.2f} руб.")
        print(f"Статус по бюджету: {cost_status}")
        print(f"Статус по срокам: {schedule_status}")
        print(f"{border}\n")
