<template>
  <div>
    <h2 style="margin-bottom: 20px; color: #333;">🍎 产品销售对比</h2>

    <el-card style="margin-bottom: 20px;">
      <div slot="header" class="card-header">
        <span>各产品销售额对比</span>
      </div>
      <div ref="productBarChart" style="height: 500px;"></div>
    </el-card>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>产品销售额占比</span>
          </div>
          <div ref="productPieChart" style="height: 400px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>产品销售数量排行</span>
          </div>
          <div ref="quantityChart" style="height: 400px;"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 20px;">
      <div slot="header" class="card-header">
        <span>产品销售明细</span>
      </div>
      <el-table :data="productData" border stripe style="width: 100%;">
        <el-table-column prop="product__name" label="产品名称" width="120"></el-table-column>
        <el-table-column prop="product__category" label="产品类别" width="100"></el-table-column>
        <el-table-column prop="total_amount" label="销售总额（元）" width="150">
          <template slot-scope="scope">
            {{ formatMoney(scope.row.total_amount) }}
          </template>
        </el-table-column>
        <el-table-column prop="total_quantity" label="销售数量" width="150">
          <template slot-scope="scope">
            {{ formatNumber(scope.row.total_quantity) }}
          </template>
        </el-table-column>
        <el-table-column label="平均单价（元）" width="120">
          <template slot-scope="scope">
            {{ (scope.row.total_amount / scope.row.total_quantity).toFixed(2) }}
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'Products',
  data() {
    return {
      productData: []
    }
  },
  mounted() {
    this.loadProductData()
  },
  methods: {
    formatMoney(value) {
      return value.toLocaleString()
    },
    formatNumber(value) {
      return value.toLocaleString()
    },
    async loadProductData() {
      try {
        const res = await this.$http.get('/api/sales-by-product/')
        this.productData = res.data
        this.initProductBarChart(res.data)
        this.initProductPieChart(res.data)
        this.initQuantityChart(res.data)
      } catch (error) {
        console.error('加载产品数据失败', error)
      }
    },
    initProductBarChart(data) {
      const chart = echarts.init(this.$refs.productBarChart)
      const colors = ['#5470c6', '#91cc75', '#fac858', '#ee6666', '#73c0de', '#3ba272', '#fc8452', '#9a60b4', '#ea7ccc']
      
      const option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: data.map(item => item.product__name),
          axisLabel: {
            rotate: 35,
            interval: 0,
            fontSize: 11
          }
        },
        yAxis: {
          type: 'value',
          axisLabel: {
            formatter: '{value} 元'
          }
        },
        series: [{
          name: '销售额',
          type: 'bar',
          barWidth: '60%',
          itemStyle: {
            color: function(params) {
              return colors[params.dataIndex % colors.length]
            },
            borderRadius: [4, 4, 0, 0]
          },
          data: data.map(item => item.total_amount)
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initProductPieChart(data) {
      const chart = echarts.init(this.$refs.productPieChart)
      const colors = ['#5470c6', '#91cc75', '#fac858', '#ee6666', '#73c0de', '#3ba272', '#fc8452', '#9a60b4', '#ea7ccc']
      
      const option = {
        tooltip: {
          trigger: 'item',
          formatter: '{b}: {c}元 ({d}%)'
        },
        legend: {
          type: 'scroll',
          orient: 'vertical',
          right: 10,
          top: 20,
          bottom: 20
        },
        series: [{
          type: 'pie',
          radius: ['30%', '65%'],
          center: ['40%', '50%'],
          data: data.map(item => ({
            name: item.product__name,
            value: item.total_amount
          })),
          color: colors,
          emphasis: {
            itemStyle: {
              shadowBlur: 10,
              shadowOffsetX: 0,
              shadowColor: 'rgba(0, 0, 0, 0.5)'
            }
          },
          label: {
            fontSize: 10
          }
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initQuantityChart(data) {
      const chart = echarts.init(this.$refs.quantityChart)
      const sortedData = [...data].sort((a, b) => b.total_quantity - a.total_quantity)
      
      const option = {
        tooltip: {
          trigger: 'axis',
          axisPointer: {
            type: 'shadow'
          }
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'value',
          axisLabel: {
            formatter: '{value}'
          }
        },
        yAxis: {
          type: 'category',
          data: sortedData.map(item => item.product__name).reverse()
        },
        series: [{
          name: '销售数量',
          type: 'bar',
          barWidth: '60%',
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
              { offset: 0, color: '#f093fb' },
              { offset: 1, color: '#f5576c' }
            ]),
            borderRadius: [0, 4, 4, 0]
          },
          data: sortedData.map(item => item.total_quantity).reverse()
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    }
  }
}
</script>

<style scoped>
.card-header {
  font-weight: 600;
  color: #333;
}
</style>
