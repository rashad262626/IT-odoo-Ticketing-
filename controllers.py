# from odoo import http


# class ItTicketing(http.Controller):
#     @http.route('/it_ticketing/it_ticketing', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/it_ticketing/it_ticketing/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('it_ticketing.listing', {
#             'root': '/it_ticketing/it_ticketing',
#             'objects': http.request.env['it_ticketing.it_ticketing'].search([]),
#         })

#     @http.route('/it_ticketing/it_ticketing/objects/<model("it_ticketing.it_ticketing"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('it_ticketing.object', {
#             'object': obj
#         })

