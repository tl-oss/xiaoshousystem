<template>
  <div>
    <h2 style="margin-bottom: 20px; color: #333;">📈 销售趋势分析</h2>

    <el-card style="margin-bottom: 20px;">
      <div slot="header" class="card-header">
        <span>月度销售趋势</span>
      </div>
      <div ref="monthlyTrendChart" style="height: 400px;"></div>
    </el-card>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>月度销售数量趋势</span>
          </div>
          <div ref="quantityTrendChart" style="height: 350px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>销售额增长率对比</span>
          </div>
          <div ref="growthChart" style="height: 350px;"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 20px;">
      <div slot="header" class="card-header">
        <span>趋势数据明细</span>
      </div>
      <el-table :data="trendData" border stripe style="width: 100%;">
        <el-table-column prop="month" label="月份" width="120"></el-table-column>
        <el-table-column prop="total_amount" label="销售总额（元）">
          <template slot-scope="scope">
            {{ formatMoney(scope.row.total_amount) }}
          </template>
        </el-table-column>
        <el-table-column prop="total_quantity" label="销售数量">
          <template slot-scope="scope">
            {{ formatNumber(scope.row.total_quantity) }}
          </template>
        </el-table-column>
        <el-table-column prop="growth" label="环比增长">
          <template slot-scope="scope">
            <span :style="{ color: scope.row.growth >= 0 ? '#67C23A' : '#F56C6C' }">
              {{ scope.row.growth >= 0 ? '+' : '' }}{{ scope.row.growth }}%
            </span>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'Trend',
  data() {
    return {
      trendData: []
    }
  },
  mounted() {
    this.loadTrendData()
  },
  methods: {
    formatMoney(value) {
      return value.toLocaleString()
    },
    formatNumber(value) {
      return value.toLocaleString()
    },
    async loadTrendData() {
      try {
        const res = await this.$http.get('/api/sales-by-month/')
        this.trendData = res.data.map((item, index, arr) => {
          const growth = index > 0 
            ? (((item.total_amount - arr[index - 1].total_amount) / arr[index - 1].total_amount) * 100).toFixed(2)
            : 0
          return { ...item, growth: parseFloat(growth) }
        })
        this.initMonthlyTrendChart(res.data)
        this.initQuantityTrendChart(res.data)
        this.initGrowthChart(this.trendData)
      } catch (error) {
        console.error('加载趋势数据失败', error)
      }
    },
    initMonthlyTrendChart(data) {
      const chart = echarts.init(this.$refs.monthlyTrendChart)
      const option = {
        tooltip: {
          trigger: 'axis'
        },
        legend: {
          data: ['销售额']
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          boundaryGap: false,
          data: data.map(item => item.month),
          axisLabel: {
            rotate: 30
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
          type: 'line',
          smooth: true,
          symbol: 'circle',
          symbolSize: 8,
          lineStyle: {
            width: 3,
            color: '#4CAF50'
          },
          itemStyle: {
            color: '#4CAF50'
          },
          areaStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: 'rgba(76, 175, 80, 0.3)' },
              { offset: 1, color: 'rgba(76, 175, 80, 0.05)' }
            ])
          },
          data: data.map(item => item.total_amount)
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initQuantityTrendChart(data) {
      const chart = echarts.init(this.$refs.quantityTrendChart)
      const option = {
        tooltip: {
          trigger: 'axis'
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          boundaryGap: false,
          data: data.map(item => item.month),
          axisLabel: {
            rotate: 30,
            fontSize: 10
          }
        },
        yAxis: {
          type: 'value'
        },
        series: [{
          name: '销售数量',
          type: 'line',
          smooth: true,
          lineStyle: {
            width: 2,
            color: '#FF9800'
          },
          itemStyle: {
            color: '#FF9800'
          },
          areaStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: 'rgba(255, 152, 0, 0.3)' },
              { offset: 1, color: 'rgba(255, 152, 0, 0.05)' }
            ])
          },
          data: data.map(item => item.total_quantity)
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initGrowthChart(data) {
      const chart = echarts.init(this.$refs.growthChart)
      const growthData = data.map(item => item.growth)
      growthData[0] = 0

      const option = {
        tooltip: {
          trigger: 'axis',
          formatter: '{b}<br/>环比增长: {c}%'
        },
        grid: {
          left: '3%',
          right: '4%',
          bottom: '3%',
          containLabel: true
        },
        xAxis: {
          type: 'category',
          data: data.map(item => item.month),
          axisLabel: {
            rotate: 30,
            fontSize: 10
          }
        },
        yAxis: {
          type: 'value',
          axisLabel: {
            formatter: '{value}%'
          }
        },
        series: [{
          name: '增长率',
          type: 'bar',
          itemStyle: {
            color: function(params) {
              return params.value >= 0 ? '#67C23A' : '#F56C6C'
            }
          },
          data: growthData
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
