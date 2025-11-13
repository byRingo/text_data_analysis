<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet version="1.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

    <xsl:output method="html" encoding="UTF-8" indent="yes"/>

    <xsl:template match="/musicCollection">
        <html>
            <head>
                <meta charset="UTF-8"/>
                <title>Музыкальные альбомы</title>
                <style>
          body {
            font-family: Arial, sans-serif;
            background-color: #f5f5f5;
          }
          table {
            border-collapse: collapse;
            width: 100%;
            background-color: #ffffff;
          }
          th, td {
            border: 1px solid #444;
            padding: 6px 8px;
            vertical-align: top;
          }
          th {
            background-color: #e0e0e0;
            text-align: left;
          }
          caption {
            font-size: 1.4em;
            font-weight: bold;
            margin-bottom: 10px;
          }
                </style>
            </head>
            <body>
                <table>
                    <caption>Музыкальные альбомы</caption>
                    <tr>
                        <th>ID</th>
                        <th>Название</th>
                        <th>Жанры</th>
                        <th>Исполнители</th>
                        <th>Дата выхода</th>
                        <th>Возраст</th>
                        <th>Композиции</th>
                    </tr>
                    <xsl:for-each select="album">
                        <tr>
                            <td>
                                <xsl:value-of select="@id"/>
                            </td>
                            <td>
                                <xsl:value-of select="title"/>
                            </td>
                            <td>
                                <xsl:for-each select="genres/genre">
                                    <xsl:value-of select="."/>
                                    <xsl:if test="position() != last()">
                                        <br/>
                                    </xsl:if>
                                </xsl:for-each>
                            </td>
                            <td>
                                <xsl:for-each select="artists/artist">
                                    <xsl:value-of select="."/>
                                    <xsl:if test="position() != last()">
                                        <br/>
                                    </xsl:if>
                                </xsl:for-each>
                            </td>
                            <td>
                                <xsl:value-of select="releaseDate"/>
                            </td>
                            <td>
                                <xsl:value-of select="ageRating"/>
                            </td>
                            <td>
                                <table>
                                    <tr>
                                        <th>№</th>
                                        <th>Название</th>
                                        <th>Длительность</th>
                                    </tr>
                                    <xsl:for-each select="tracks/track">
                                        <tr>
                                            <td>
                                                <xsl:value-of select="@number"/>
                                            </td>
                                            <td>
                                                <xsl:value-of select="title"/>
                                            </td>
                                            <td>
                                                <xsl:value-of select="duration"/>
                                            </td>
                                        </tr>
                                    </xsl:for-each>
                                </table>
                            </td>
                        </tr>
                    </xsl:for-each>
                </table>
            </body>
        </html>
    </xsl:template>

</xsl:stylesheet>
