from odoo import models, fields


class MaintenanceReportWizard(models.TransientModel):
    _name = 'maintenance.report.wizard'
    _description = 'Maintenance Report Wizard'

    date_from = fields.Date(string="From Date", required=True)
    date_to = fields.Date(string="To Date", required=True)
    number_of_weeks = fields.Integer(default=1)
    maintenance_project_id = fields.Many2one('maintenance.project', string='Project')
    maintenance_building_id = fields.Many2one('maintenance.building', string='Location')

    def action_print_report(self):
        return self.env.ref('maintenance_monthly_report.report_maintenance_with_images_action').report_action(self)
