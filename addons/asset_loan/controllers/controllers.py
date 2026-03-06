# -*- coding: utf-8 -*-
# from odoo import http


# class AssetLoan(http.Controller):
#     @http.route('/asset_loan/asset_loan', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/asset_loan/asset_loan/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('asset_loan.listing', {
#             'root': '/asset_loan/asset_loan',
#             'objects': http.request.env['asset_loan.asset_loan'].search([]),
#         })

#     @http.route('/asset_loan/asset_loan/objects/<model("asset_loan.asset_loan"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('asset_loan.object', {
#             'object': obj
#         })

