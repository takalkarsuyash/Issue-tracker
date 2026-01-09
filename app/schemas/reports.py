from pydantic import BaseModel


class TopAssigneeReport(BaseModel):
    assignee_id: int
    issue_count: int


class AverageLatencyReport(BaseModel):
    average_resolution_time_seconds: float
