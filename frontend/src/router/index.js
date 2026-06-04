import Vue from 'vue'
import VueRouter from 'vue-router'
import Overview from '../views/Overview.vue'
import Products from '../views/Products.vue'
import Trend from '../views/Trend.vue'
import Regions from '../views/Regions.vue'
import Category from '../views/Category.vue'
import Report from '../views/Report.vue'
import ImportData from '../views/ImportData.vue'

Vue.use(VueRouter)

const routes = [
  {
    path: '/',
    name: 'Overview',
    component: Overview
  },
  {
    path: '/products',
    name: 'Products',
    component: Products
  },
  {
    path: '/trend',
    name: 'Trend',
    component: Trend
  },
  {
    path: '/regions',
    name: 'Regions',
    component: Regions
  },
  {
    path: '/category',
    name: 'Category',
    component: Category
  },
  {
    path: '/report',
    name: 'Report',
    component: Report
  },
  {
    path: '/import',
    name: 'ImportData',
    component: ImportData
  }
]

const router = new VueRouter({
  mode: 'history',
  routes
})

export default router
