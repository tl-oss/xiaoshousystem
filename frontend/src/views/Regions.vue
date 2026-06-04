<template>
  <div>
    <h2 style="margin-bottom: 20px; color: #333;">📍 地区销售统计</h2>

    <el-card style="margin-bottom: 20px;">
      <div slot="header" class="card-header">
        <span>各地区销售额对比</span>
      </div>
      <div ref="regionBarChart" style="height: 400px;"></div>
    </el-card>

    <el-row :gutter="20">
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>地区销售额占比</span>
          </div>
          <div ref="regionPieChart" style="height: 350px;"></div>
        </el-card>
      </el-col>
      <el-col :span="12">
        <el-card>
          <div slot="header" class="card-header">
            <span>各省份销售分布</span>
          </div>
          <div ref="provinceChart" style="height: 350px;"></div>
        </el-card>
      </el-col>
    </el-row>

    <el-card style="margin-top: 20px;">
      <div slot="header" class="card-header">
        <span>地区销售明细</span>
      </div>
      <el-table :data="regionData" border stripe style="width: 100%;">
        <el-table-column type="index" label="排名" width="60"></el-table-column>
        <el-table-column prop="region__name" label="地区名称" width="120"></el-table-column>
        <el-table-column prop="region__province" label="省份" width="100"></el-table-column>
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
        <el-table-column label="占比" width="100">
          <template slot-scope="scope">
            {{ ((scope.row.total_amount / totalSales) * 100).toFixed(2) }}%
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import * as echarts from 'echarts'

export default {
  name: 'Regions',
  data() {
    return {
      regionData: [],
      totalSales: 0
    }
  },
  mounted() {
    this.loadRegionData()
  },
  methods: {
    formatMoney(value) {
      return value.toLocaleString()
    },
    formatNumber(value) {
      return value.toLocaleString()
    },
    async loadRegionData() {
      try {
        const res = await this.$http.get('/api/sales-by-region/')
        this.regionData = res.data
        this.totalSales = res.data.reduce((sum, item) => sum + item.total_amount, 0)
        this.initRegionBarChart(res.data)
        this.initRegionPieChart(res.data)
        this.initProvinceChart(res.data)
      } catch (error) {
        console.error('加载地区数据失败', error)
      }
    },
    initRegionBarChart(data) {
      const chart = echarts.init(this.$refs.regionBarChart)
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
          data: data.map(item => item.region__name)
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
            color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
              { offset: 0, color: '#4facfe' },
              { offset: 1, color: '#00f2fe' }
            ]),
            borderRadius: [4, 4, 0, 0]
          },
          data: data.map(item => item.total_amount)
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initRegionPieChart(data) {
      const chart = echarts.init(this.$refs.regionPieChart)
      const colors = ['#5470c6', '#91cc75', '#fac858', '#ee6666', '#73c0de', '#3ba272', '#fc8452', '#9a60b4', '#ea7ccc', '#48b4bd']
      
      const option = {
        tooltip: {
          trigger: 'item',
          formatter: '{b}: {c}元 ({d}%)'
        },
        legend: {
          orient: 'vertical',
          right: 10,
          top: 'center'
        },
        series: [{
          type: 'pie',
          radius: ['35%', '65%'],
          center: ['40%', '50%'],
          data: data.map(item => ({
            name: item.region__name,
            value: item.total_amount
          })),
          color: colors,
          emphasis: {
            itemStyle: {
              shadowBlur: 10,
              shadowOffsetX: 0,
              shadowColor: 'rgba(0, 0, 0, 0.5)'
            }
          }
        }]
      }
      chart.setOption(option)
      window.addEventListener('resize', () => chart.resize())
    },
    initProvinceChart(data) {
      const chart = echarts.init(this.$refs.provinceChart)
      
      const provinceData = {}
      data.forEach(item => {
        const province = item.region__province
        if (!provinceData[province]) {
          provinceData[province] = 0
        }
        provinceData[province] += item.total_amount
      })
      
      const provinceList = Object.keys(provinceData).map(key => ({
        name: key,
        value: provinceData[key]
      }))
      
      const option = {
        tooltip: {
          trigger: 'item',
          formatter: '{b}: {c}元'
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
            formatter: '{value} 元'
          }
        },
        yAxis: {
          type: 'category',
          data: provinceList.map(item => item.name)
        },
        series: [{
          name: '销售额',
          type: 'bar',
          itemStyle: {
            color: new echarts.graphic.LinearGradient(0, 0, 1, 0, [
              { offset: 0, color: '#667eea' },
              { offset: 1, color: '#764ba2' }
            ]),
            borderRadius: [0, 4, 4, 0]
          },
          data: provinceList.map(item => item.value)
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
