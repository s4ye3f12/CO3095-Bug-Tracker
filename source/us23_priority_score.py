# US23 (Sprint 1, 5 points) - Keya
# As a project manager, I want each bug to get an automatic priority score
# based on severity, number of affected users, age and customer impact so
# that the backlog is ordered objectively.

from source.constants import SEVERITIES


class PriorityCalculator:

    # Returns a priority score from 0 to 100 for a bug.
    # Severity gives up to 40 points, affected users up to 30, age up to 15
    # and being customer facing adds 15.
    def calculate_priority_score(self, severity, affected_users, age_days,
                                 customer_facing):
        if severity not in SEVERITIES:
            raise Exception("Invalid severity")
        if affected_users < 0 or age_days < 0:
            raise Exception("Affected users and age cannot be negative")

        score = 0
        if severity == "critical":
            score += 40
        elif severity == "high":
            score += 30
        elif severity == "medium":
            score += 20
        else:
            score += 10

        if affected_users >= 1000:
            score += 30
        elif affected_users >= 100:
            score += 20
        elif affected_users >= 10:
            score += 10
        elif affected_users >= 1:
            score += 5

        if age_days > 30:
            score += 15
        elif age_days > 7:
            score += 10
        elif age_days > 1:
            score += 5

        if customer_facing:
            score += 15
        return score

    # Takes a list of bugs as (bug_id, severity, affected_users, age_days,
    # customer_facing) and returns (bug_id, score) pairs from highest to
    # lowest score. Bugs with the same score keep their original order.
    def rank_backlog(self, bugs):
        ranked = []
        for bug in bugs:
            bug_id, severity, affected_users, age_days, customer_facing = bug
            score = self.calculate_priority_score(severity, affected_users,
                                                  age_days, customer_facing)
            ranked.append((bug_id, score))
        ranked.sort(key=lambda pair: pair[1], reverse=True)
        return ranked
