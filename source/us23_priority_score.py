# US23 (Sprint 1, 5 points) - Keya
# As a project manager, I want each bug to get an automatic priority score
# based on severity, number of affected users, age and customer impact so
# that the backlog is ordered objectively.


class PriorityCalculator:

    # Returns a priority score from 0 to 100 for a bug.
    def calculate_priority_score(self, severity, affected_users, age_days,
                                 customer_facing):
        pass

    # Returns the list of bugs sorted from highest to lowest score.
    def rank_backlog(self, bugs):
        pass
